"""Deterministic static checks for the paper-write-skill.

Usage:
    python scripts/static_check.py [--root <skill root>] [--out <json path>]

Checks
  1. relative markdown links resolve
  2. resource front matter contains required fields (per resource-schema.md)
  3. template budgets: required-move target sum <= global target, optional sum tracked
  4. index.md registers every file under resources/
  5. active templates follow references/template-guide.md (5-section format:
     overview table + 8 concise bullets per move including 参考表达, no lower-layer
     field leaks, length and source-leakage warnings)

Exit code 0 = all checks pass, 1 = at least one hard failure.
"""
import argparse
import json
import re
import sys
from pathlib import Path

REQUIRED_FRONTMATTER = ["id", "kind", "version", "status", "sources", "evidence_level", "tags"]
TEMPLATE_EXTRA = ["recommended_budget", "applicability"]
ACTIVE_TEMPLATE_EXTRA = ["strategy"]
REQUIRED_SECTIONS = ["整体写作策略", "语步总览", "逐语步写作指导", "全局逻辑约束"]
FORBIDDEN_SECTIONS = ["适配原则"]
MOVE_FIELDS = [
    "核心任务", "信息结构", "句型与参考表达",
    "篇幅参考", "逻辑衔接", "常见避坑",
]
LOWER_LAYER_FIELDS = [
    "实际统计", "原文分析依据", "不可迁移内容", "适用边界",
    "合并条件", "拒绝条件", "内容限制", "必要性",
]
MAX_MOVE_LINES = 10
MAX_TEMPLATE_LINES = 160

MOVE_RE = re.compile(r"^#{2,3}\s+(?:Move\s+|M|P)(\d+)\s*[.．：:]", re.M)
BUDGET_RE = re.compile(r"目标[：:]?\s*(\d+(?:\.\d+)?)")
GLOBAL_RE = re.compile(r"(?:目标|推荐篇幅[^\n]*?约?|推荐篇幅[：:]?\s*\*?\*?)\s*(\d+(?:\.\d+)?)\s*词")


def front_matter(text):
    if not text.startswith("---"):
        return None, text
    parts = text.split("---", 2)
    if len(parts) < 3:
        return None, text
    return parts[1], parts[2]


def parse_fm(block):
    data, key, buf = {}, None, []
    for line in block.splitlines():
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m:
            if key:
                data[key] = " ".join(buf).strip()
            key, buf = m.group(1), [m.group(2)]
        elif key is not None:
            buf.append(line.strip())
    if key:
        data[key] = " ".join(buf).strip()
    return data


def check_links(root):
    broken, checked = [], 0
    for path in root.rglob("*.md"):
        if "workspace" in path.parts:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", text):
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            target = target.split("#")[0].strip()
            if not target:
                continue
            checked += 1
            if not (path.parent / target).exists():
                broken.append({"file": str(path.relative_to(root)), "link": target})
    return {"links_checked": checked, "broken_links": broken}


def check_resources(root):
    results = []
    res_dir = root / "resources"
    for path in sorted(res_dir.rglob("*.md")):
        if path.name == "index.md":
            continue
        block, _ = front_matter(path.read_text(encoding="utf-8", errors="replace"))
        rel = str(path.relative_to(root))
        if block is None:
            results.append({"file": rel, "error": "missing front matter"})
            continue
        fm = parse_fm(block)
        missing = [f for f in REQUIRED_FRONTMATTER if f not in fm]
        if fm.get("kind") == "template":
            missing += [f for f in TEMPLATE_EXTRA if f not in fm]
            if fm.get("status") != "retired":
                missing += [f for f in ACTIVE_TEMPLATE_EXTRA if f not in fm]
        results.append({"file": rel, "kind": fm.get("kind"), "status": fm.get("status"),
                        "missing_frontmatter": missing})
    return results


def parse_overview_necessity(body):
    """Map move number -> necessity text from ## 2. 语步总览 table if present."""
    nec = {}
    for line in body.splitlines():
        m = re.match(r"^\|\s*M(\d+)\s*\|[^|]+\|[^|]+\|[^|]+\|[^|]+\|\s*([^|]+)\|", line)
        if m:
            nec[int(m.group(1))] = m.group(2).strip()
    return nec


def check_budgets(root):
    out = []
    for path in sorted((root / "resources").rglob("templates/*.md")):
        text = path.read_text(encoding="utf-8", errors="replace")
        _, body = front_matter(text)
        parts = re.split(r"(?=^#{2,3}\s+(?:Move\s+|M)\d+\s*[.．：:])", body, flags=re.M)
        head = parts[0]
        gm = GLOBAL_RE.search(head)
        if not gm:
            out.append({"file": str(path.relative_to(root)), "error": "no global target declared"})
            continue
        global_target = float(gm.group(1))
        ov_nec = parse_overview_necessity(head)
        moves = []
        for part in parts[1:]:
            m = MOVE_RE.match(part)
            if not m:
                continue
            num = int(m.group(1))
            chunk = re.split(r"(?=^##\s)", part[3:], flags=re.M)[0]
            bm = BUDGET_RE.search(chunk)
            n_txt = ov_nec.get(num, "")
            optional = (
                "可选" in n_txt
                or "条件" in n_txt
                or bool(re.search(r"必要性\s*(?:\*\*)?\s*[|：:]\s*(?:可选|条件)", chunk))
            )
            moves.append({"move": num,
                          "target": float(bm.group(1)) if bm else None,
                          "optional": optional})
        required = sum(m["target"] for m in moves if m["target"] and not m["optional"])
        optional = sum(m["target"] for m in moves if m["target"] and m["optional"])
        out.append({"file": str(path.relative_to(root)), "moves": len(moves),
                    "global_target": global_target,
                    "required_sum": required, "optional_sum": optional,
                    "total": required + optional,
                    "required_within_global": required <= global_target,
                    "total_within_global": required + optional <= global_target})
    return out


def check_template_format(root):
    out = []
    for path in sorted((root / "resources").rglob("templates/*.md")):
        text = path.read_text(encoding="utf-8", errors="replace")
        block, body = front_matter(text)
        fm = parse_fm(block or "")
        if fm.get("status") == "retired":
            continue
        problems, warnings = [], []
        missing_sec = [s for s in REQUIRED_SECTIONS if not re.search(r"^##\s+\d+\.\s*" + s, body, re.M)]
        if missing_sec:
            problems.append(f"missing sections: {missing_sec}")
        forbidden_sec = [s for s in FORBIDDEN_SECTIONS if re.search(r"^##\s+(?:\d+\.\s*)?" + s, body, re.M)]
        if forbidden_sec:
            problems.append(f"forbidden sections: {forbidden_sec}")
        if re.search(r"\|\s*必要性\s*\|", body):
            problems.append("overview table contains forbidden 必要性 column")
        parts = re.split(r"(?=^###\s+[MP]\d+\s*[.．：:])", body, flags=re.M)
        moves = [p for p in parts[1:] if re.match(r"^###\s+[MP](\d+)\s*[.．：:]", p)]
        if not moves:
            problems.append("no ### M<N>. or ### P<N>. moves found")
        for part in moves:
            num = re.match(r"^###\s+([MP]\d+)", part).group(1)
            chunk = re.split(r"(?=^##\s)", part[3:], flags=re.M)[0]
            missing = [f for f in MOVE_FIELDS if f"**{f}" not in chunk]
            if missing:
                problems.append(f"{num} missing: {missing}")
            if "常见避坑" in chunk and ("❌" not in chunk or "✓" not in chunk):
                warnings.append(f"{num} 常见避坑 missing ❌/✓ contrast")
            leaked = [f for f in LOWER_LAYER_FIELDS if re.search(r"(?:\*\*|\|\s*)" + f, chunk)]
            if leaked:
                problems.append(f"{num} lower-layer fields: {leaked}")
            n_lines = len([l for l in chunk.splitlines() if l.strip()])
            if n_lines > MAX_MOVE_LINES:
                warnings.append(f"{num} has {n_lines} non-empty lines (> {MAX_MOVE_LINES})")
        total = len(text.splitlines())
        if total > MAX_TEMPLATE_LINES:
            warnings.append(f"template has {total} lines (> {MAX_TEMPLATE_LINES})")
        out.append({"file": str(path.relative_to(root)), "moves": len(moves),
                    "problems": problems, "warnings": warnings})
    return out


def check_index(root):
    index = (root / "resources" / "index.md").read_text(encoding="utf-8", errors="replace")
    missing = []
    for path in sorted((root / "resources").rglob("*.md")):
        if path.name == "index.md":
            continue
        rel = path.relative_to(root / "resources").as_posix()
        if rel not in index:
            missing.append(rel)
    return {"registered_files": len(list((root / "resources").rglob("*.md"))) - 1,
            "unregistered": missing}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(Path(__file__).resolve().parents[1]))
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    root = Path(args.root).resolve()

    links = check_links(root)
    resources = check_resources(root)
    budgets = check_budgets(root)
    index = check_index(root)
    template_format = check_template_format(root)

    hard_fail = []
    if links["broken_links"]:
        hard_fail.append("broken links")
    for r in resources:
        if r.get("error") or r.get("missing_frontmatter"):
            hard_fail.append("frontmatter: " + r["file"])
    for b in budgets:
        if b.get("error"):
            hard_fail.append("budget: " + b["file"])
        elif not b.get("required_within_global"):
            hard_fail.append("budget exceeds global target: " + b["file"])
    if index["unregistered"]:
        hard_fail.append("unregistered resources")
    for t in template_format:
        if t["problems"]:
            hard_fail.append("template format: " + t["file"])

    report = {"root": str(root), "links": links, "resources": resources,
              "budgets": budgets, "index": index, "template_format": template_format,
              "summary": {"hard_failures": hard_fail, "passed": not hard_fail}}
    text = json.dumps(report, ensure_ascii=False, indent=2)
    if args.out:
        Path(args.out).write_text(text + "\n", encoding="utf-8")
    print(text)
    return 1 if hard_fail else 0


if __name__ == "__main__":
    sys.exit(main())
