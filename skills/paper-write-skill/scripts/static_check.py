"""Deterministic static checks for paper-write-skill and project knowledge bases.

Supports both layouts automatically via YAML front matter `kind`:
  - Paper-first (recommended for user projects): papers/<paper-id>/paper.md + <unit>/{example,analysis,strategy,template}.md
  - Section-first (legacy / built-in skill examples): <section>/{examples,analyses,strategies,templates}/*.md

Usage:
    python scripts/static_check.py [--root <skill root>] [--resources <knowledge dir>] [--strict] [--out <json path>]

Checks
  1. relative markdown links resolve (whole skill repo, or --resources dir when specified)
  2. resource front matter contains required fields (per resource-schema.md)
     and enforces evidence_level vs sources count gate (multi-source requires >= 3 sources)
  3. template budgets: supports M<N>, P<N>, V<N> (figures), T<N> (tables);
     enforces word-count target sums for text templates and supports layout budgets for figures/tables
  4. index.md bidirectional consistency: every .md under resources dir is linked in
     index.md, and every local link in index.md resolves to an existing file
  5. active templates follow references/template-guide.md (4-section format +
     6 concise bullets per move/module including 句型与参考表达 and ❌/✓ 常见避坑,
     no lower-layer field leaks, length warnings)
  6. active paper cards, examples, analyses, and strategies follow references/section-analysis-guide.md
     (including figures & tables; --strict promotes field warnings to hard failures)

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
VISUAL_SECTIONS = {"figures", "tables"}

TEXT_TEMPLATE_SECTIONS = [
    ("整体写作策略", r"^##\s+\d+\.\s*整体写作策略"),
    ("语步总览", r"^##\s+\d+\.\s*语步总览"),
    ("逐语步写作指导", r"^##\s+\d+\.\s*逐语步写作指导"),
    ("全局逻辑约束", r"^##\s+\d+\.\s*全局逻辑约束"),
]
VISUAL_TEMPLATE_SECTIONS = [
    ("整体策略", r"^##\s+\d+\.\s*整体(?:写作|设计)策略"),
    ("总览", r"^##\s+\d+\.\s*(?:语步|设计模块)总览"),
    ("逐模块指导", r"^##\s+\d+\.\s*(?:逐语步写作指导|逐模块设计指导)"),
    ("全局约束", r"^##\s+\d+\.\s*全局(?:逻辑|设计)约束"),
]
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

MOVE_RE = re.compile(r"^#{2,3}\s+(?:Move\s+|M|P|V|T)(\d+)\s*[.．：:]", re.M)
BUDGET_RE = re.compile(r"目标[：:]?\s*(\d+(?:\.\d+)?)")
GLOBAL_RE = re.compile(r"(?:目标|推荐篇幅[^\n]*?约?|推荐篇幅[：:]?\s*\*?\*?)\s*(\d+(?:\.\d+)?)\s*词")
MD_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
TABLE_SEP_RE = re.compile(r"^\|\s*[-:]+", re.M)

STRATEGY_REQUIRED_SECTIONS = [
    ("核心论证路径", r"^##\s+(?:\d+\.\s*)?.*核心(?:论证|视觉|设计)?路径"),
    ("可迁移规律", r"^##\s+(?:\d+\.\s*)?.*可迁移规律"),
    ("适用与不适用", r"^##\s+(?:\d+\.\s*)?.*适用"),
    ("预算依据", r"^##\s+(?:\d+\.\s*)?.*预算依据"),
    ("支持与反例", r"^##\s+(?:\d+\.\s*)?.*支持与反例"),
]

ANALYSIS_REQUIRED_SECTIONS = [
    ("统计", r"^##\s+(?:\d+\.\s*)?.*统计"),
    ("逐单位分析", r"^##\s+(?:\d+\.\s*)?.*(?:逐句|逐段|逐单位|结构拆解|功能)"),
    ("逻辑与语步", r"^##\s+(?:\d+\.\s*)?.*(?:逻辑|语步)"),
    ("缺口与限制", r"^##\s+(?:\d+\.\s*)?.*(?:缺口|限制|不迁移)"),
]

VISUAL_ANALYSIS_REQUIRED_SECTIONS = [
    ("概览与统计", r"^##\s+(?:\d+\.\s*)?.*(?:概览|统计)"),
    ("逐图/逐表分析", r"^##\s+(?:\d+\.\s*)?.*(?:逐图|逐表|逐单位|设计分析)"),
    ("叙事与图文/表文配合", r"^##\s+(?:\d+\.\s*)?.*(?:叙事|视觉流|证据链|图文|表文|配合|逻辑)"),
    ("缺口与限制", r"^##\s+(?:\d+\.\s*)?.*(?:缺口|限制|不迁移)"),
]

ANALYSIS_FIELD_CHECKS = [
    ("统计口径", r"口径"),
    ("读者疑问", r"读者疑问"),
    ("前后依赖", r"前后|依赖"),
    ("句法/修辞", r"句法|修辞"),
    ("表达重心", r"重心"),
    ("写作弱点", r"弱点"),
    ("不可迁移内容", r"不可迁移|不迁移"),
]

VISUAL_ANALYSIS_FIELD_CHECKS = [
    ("Caption/图注表注", r"Caption|caption|图注|表注"),
    ("设计弱点", r"弱点"),
    ("不可迁移内容", r"不可迁移|不迁移"),
]


def front_matter(text):
    if not text.startswith("---"):
        return None, text
    parts = text.split("---", 2)
    if len(parts) < 3:
        return None, text
    return parts[1], parts[2]


def parse_fm_raw(block):
    """Parse front matter preserving newlines for multiline lists."""
    data, key, buf = {}, None, []
    for line in block.splitlines():
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m:
            if key:
                data[key] = "\n".join(buf).strip()
            key, buf = m.group(1), [m.group(2)]
        elif key is not None:
            buf.append(line.rstrip())
    if key:
        data[key] = "\n".join(buf).strip()
    return data


def parse_fm(block):
    raw = parse_fm_raw(block)
    return {k: " ".join(line.strip() for line in v.splitlines()).strip() for k, v in raw.items()}


def parse_yaml_list(val):
    """Parse a YAML inline list ([a, b]) or block list (- a\n- b) respecting quotes."""
    val = (val or "").strip()
    if not val:
        return []
    if val.startswith("[") and val.endswith("]"):
        inner = val[1:-1].strip()
        if not inner:
            return []
        items, cur, quote = [], [], None
        for ch in inner:
            if quote:
                if ch == quote:
                    quote = None
                else:
                    cur.append(ch)
            elif ch in ('"', "'"):
                quote = ch
            elif ch == ",":
                item = "".join(cur).strip()
                if item:
                    items.append(item)
                cur = []
            else:
                cur.append(ch)
        last = "".join(cur).strip()
        if last:
            items.append(last)
        return items
    items = []
    for line in val.splitlines():
        s = line.strip()
        if s.startswith("- "):
            item = s[2:].strip().strip('"').strip("'")
            if item:
                items.append(item)
    if items:
        return items
    cleaned = val.strip('"').strip("'")
    return [cleaned] if cleaned else []


def rel_str(path, base):
    try:
        return path.relative_to(base).as_posix()
    except ValueError:
        return str(path)


def strip_code(text):
    """Remove fenced code blocks and inline code spans before scanning links."""
    text = re.sub(r"```[\s\S]*?```", "", text)
    text = re.sub(r"`[^`\n]+`", "", text)
    return text


def iter_resource_docs(res_dir):
    """Yield (path, fm_raw, fm, body) for every non-index .md file under res_dir."""
    for path in sorted(res_dir.rglob("*.md")):
        if path.name == "index.md":
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        block, body = front_matter(text)
        if block is None:
            yield path, None, None, body
        else:
            yield path, parse_fm_raw(block), parse_fm(block), body


def check_links(scan_root):
    broken, checked = [], 0
    for path in sorted(scan_root.rglob("*.md")):
        if "workspace" in path.parts:
            continue
        text = strip_code(path.read_text(encoding="utf-8", errors="replace"))
        for target in MD_LINK_RE.findall(text):
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            target = target.split("#")[0].strip()
            if not target:
                continue
            checked += 1
            if not (path.parent / target).exists():
                broken.append({"file": rel_str(path, scan_root), "link": target})
    return {"links_checked": checked, "broken_links": broken}


def check_resources(res_dir, base_rel):
    results = []
    for path, fm_raw, fm, _ in iter_resource_docs(res_dir):
        rel = rel_str(path, base_rel)
        if fm is None:
            results.append({"file": rel, "error": "missing front matter"})
            continue
        missing = [f for f in REQUIRED_FRONTMATTER if f not in fm]
        if fm.get("kind") == "template":
            missing += [f for f in TEMPLATE_EXTRA if f not in fm]
            if fm.get("status") != "retired":
                missing += [f for f in ACTIVE_TEMPLATE_EXTRA if f not in fm]

        gate_errors = []
        sources_list = parse_yaml_list(fm_raw.get("sources", ""))
        if "sources" in fm and not sources_list:
            gate_errors.append("sources list is empty")
        ev = fm.get("evidence_level", "").lower()
        if "multi-source" in ev and len(sources_list) < 3:
            gate_errors.append(
                f"evidence_level=multi-source requires >=3 sources, got {len(sources_list)}"
            )

        entry = {
            "file": rel,
            "kind": fm.get("kind"),
            "section": fm.get("section"),
            "status": fm.get("status"),
            "sources_count": len(sources_list),
            "missing_frontmatter": missing,
        }
        if gate_errors:
            entry["evidence_errors"] = gate_errors
        results.append(entry)
    return results


def parse_overview_necessity(body):
    """Map move/module number -> necessity text from ## 2. overview table if present."""
    nec = {}
    for line in body.splitlines():
        m = re.match(r"^\|\s*[MPVT](\d+)\s*\|[^|]+\|[^|]+\|[^|]+\|[^|]+\|\s*([^|]+)\|", line)
        if m:
            nec[int(m.group(1))] = m.group(2).strip()
    return nec


def check_budgets(res_dir, base_rel):
    out = []
    for path, _, fm, body in iter_resource_docs(res_dir):
        if fm is None or fm.get("kind") != "template":
            continue
        section = (fm.get("section") or "").lower()
        parts = re.split(r"(?=^#{2,3}\s+(?:Move\s+|M|P|V|T)\d+\s*[.．：:])", body, flags=re.M)
        head = parts[0]
        gm = GLOBAL_RE.search(head)
        if not gm:
            if section in VISUAL_SECTIONS:
                moves_cnt = sum(1 for p in parts[1:] if MOVE_RE.match(p))
                out.append({
                    "file": rel_str(path, base_rel),
                    "moves": moves_cnt,
                    "budget_mode": "visual-layout",
                    "required_within_global": True,
                })
            else:
                out.append({"file": rel_str(path, base_rel), "error": "no global target declared"})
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
        out.append({"file": rel_str(path, base_rel), "moves": len(moves),
                    "global_target": global_target,
                    "required_sum": required, "optional_sum": optional,
                    "total": required + optional,
                    "required_within_global": required <= global_target,
                    "total_within_global": required + optional <= global_target})
    return out


def check_template_format(res_dir, base_rel):
    out = []
    for path, _, fm, body in iter_resource_docs(res_dir):
        if fm is None or fm.get("kind") != "template" or fm.get("status") == "retired":
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        section = (fm.get("section") or "").lower()
        sec_spec = VISUAL_TEMPLATE_SECTIONS if section in VISUAL_SECTIONS else TEXT_TEMPLATE_SECTIONS

        problems, warnings = [], []
        missing_sec = [name for name, pat in sec_spec if not re.search(pat, body, re.M)]
        if missing_sec:
            problems.append(f"missing sections: {missing_sec}")
        forbidden_sec = [s for s in FORBIDDEN_SECTIONS if re.search(r"^##\s+(?:\d+\.\s*)?" + s, body, re.M)]
        if forbidden_sec:
            problems.append(f"forbidden sections: {forbidden_sec}")
        if re.search(r"\|\s*必要性\s*\|", body):
            problems.append("overview table contains forbidden 必要性 column")
        parts = re.split(r"(?=^###\s+[MPVT]\d+\s*[.．：:])", body, flags=re.M)
        moves = [p for p in parts[1:] if re.match(r"^###\s+[MPVT](\d+)\s*[.．：:]", p)]
        if not moves:
            problems.append("no ### M<N>., P<N>., V<N>., or T<N>. moves/modules found")
        for part in moves:
            num = re.match(r"^###\s+([MPVT]\d+)", part).group(1)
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
        out.append({"file": rel_str(path, base_rel), "moves": len(moves),
                    "problems": problems, "warnings": warnings})
    return out


def check_layer_formats(res_dir, base_rel):
    """Validate structure of active paper cards, examples, analyses, and strategies."""
    out = []
    for path, _, fm, body in iter_resource_docs(res_dir):
        if fm is None or fm.get("status") == "retired":
            continue
        rel_in_res = path.relative_to(res_dir)
        kind = fm.get("kind")
        section = (fm.get("section") or "").lower()
        # Legacy top-level papers/<id>.md source cards tagged kind: example
        if rel_in_res.parts[0] == "papers" and len(rel_in_res.parts) == 2 and kind == "example":
            continue
        if kind not in ("paper", "example", "analysis", "strategy"):
            continue

        problems, warnings = [], []
        if kind == "paper":
            if not re.search(r"^##\s+.*(?:书目|读取范围|信息)", body, re.M):
                problems.append("missing biblio/scope section (## ...书目/读取范围)")
            if not TABLE_SEP_RE.search(body):
                problems.append("missing structured table in paper.md")
            if not re.search(r"映射|原始章节", body):
                warnings.append("missing original-section-to-function mapping table")
        elif kind == "example":
            if not re.search(r"^##\s+.*(?:定位|清单)", body, re.M):
                problems.append("missing locator/inventory section (## ...定位/清单)")
            if not TABLE_SEP_RE.search(body):
                problems.append("missing structured locator/inventory table")
            if not re.search(r"^##\s+.*(?:口径|核实|边界|统计)", body, re.M):
                problems.append("missing scope/counting section (## ...口径/核实/边界/统计)")
            if "口径" not in body:
                warnings.append("missing explicit counting methodology (口径)")
        elif kind == "analysis":
            if not TABLE_SEP_RE.search(body):
                problems.append("missing structured markdown table (freeform prose analysis not allowed)")
            if section in VISUAL_SECTIONS:
                req_secs = VISUAL_ANALYSIS_REQUIRED_SECTIONS
                field_checks = VISUAL_ANALYSIS_FIELD_CHECKS
            else:
                req_secs = ANALYSIS_REQUIRED_SECTIONS
                field_checks = ANALYSIS_FIELD_CHECKS
            missing_sec = [name for name, pat in req_secs if not re.search(pat, body, re.M)]
            if missing_sec:
                problems.append(f"missing sections: {missing_sec}")
            missing_fields = [name for name, pat in field_checks if not re.search(pat, body)]
            if missing_fields:
                warnings.append(f"missing recommended field markers: {missing_fields}")
        elif kind == "strategy":
            missing_sec = [
                name for name, pat in STRATEGY_REQUIRED_SECTIONS
                if not re.search(pat, body, re.M)
            ]
            if missing_sec:
                problems.append(f"missing sections: {missing_sec}")

        out.append({
            "file": rel_str(path, base_rel),
            "kind": kind,
            "section": section,
            "problems": problems,
            "warnings": warnings,
        })
    return out


def check_index(res_dir):
    index_path = res_dir / "index.md"
    if not index_path.exists():
        return {"error": f"missing index.md in {res_dir}", "registered_files": 0,
                "unregistered": [], "stale_links": []}
    index_text = index_path.read_text(encoding="utf-8", errors="replace")

    linked_files = set()
    stale_links = []
    res_resolved = res_dir.resolve()
    for target in MD_LINK_RE.findall(strip_code(index_text)):
        if target.startswith(("http://", "https://", "#", "mailto:")):
            continue
        clean = target.split("#")[0].strip()
        if not clean:
            continue
        resolved = (res_dir / clean).resolve()
        if not resolved.exists():
            stale_links.append(clean)
            continue
        try:
            linked_files.add(resolved.relative_to(res_resolved).as_posix())
        except ValueError:
            pass

    all_files = [
        p.relative_to(res_dir).as_posix()
        for p in sorted(res_dir.rglob("*.md"))
        if p.name != "index.md"
    ]
    unregistered = [rel for rel in all_files if rel not in linked_files]
    return {
        "registered_files": len(all_files),
        "unregistered": unregistered,
        "stale_links": stale_links,
    }


def main():
    ap = argparse.ArgumentParser(
        description="Static validator for paper-write-skill and project knowledge bases."
    )
    ap.add_argument("--root", default=str(Path(__file__).resolve().parents[1]),
                    help="Skill root directory (default: parent of scripts/)")
    ap.add_argument("--resources", default=None,
                    help="Knowledge base directory (default: <root>/resources). "
                         "Use this for user project libraries like ./paper-knowledge")
    ap.add_argument("--strict", action="store_true",
                    help="Treat layer-format warnings (e.g. missing 12-field markers) as hard failures")
    ap.add_argument("--out", default=None, help="Optional JSON report output path")
    args = ap.parse_args()

    root = Path(args.root).resolve()
    if args.resources:
        res_dir = Path(args.resources).resolve()
        link_root = res_dir
        base_rel = res_dir
    else:
        res_dir = root / "resources"
        link_root = root
        base_rel = root

    if not res_dir.exists():
        print(json.dumps({"error": f"resources directory not found: {res_dir}"}, ensure_ascii=False))
        return 1

    links = check_links(link_root)
    resources = check_resources(res_dir, base_rel)
    budgets = check_budgets(res_dir, base_rel)
    index = check_index(res_dir)
    template_format = check_template_format(res_dir, base_rel)
    layer_format = check_layer_formats(res_dir, base_rel)

    hard_fail = []
    if links["broken_links"]:
        hard_fail.append("broken links")
    for r in resources:
        if r.get("error") or r.get("missing_frontmatter"):
            hard_fail.append("frontmatter: " + r["file"])
        if r.get("evidence_errors"):
            hard_fail.append("evidence gate: " + r["file"])
    for b in budgets:
        if b.get("error"):
            hard_fail.append("budget: " + b["file"])
        elif not b.get("required_within_global"):
            hard_fail.append("budget exceeds global target: " + b["file"])
    if index.get("error"):
        hard_fail.append("index: " + index["error"])
    if index["unregistered"]:
        hard_fail.append("unregistered resources")
    if index["stale_links"]:
        hard_fail.append("stale links in index.md")
    for t in template_format:
        if t["problems"]:
            hard_fail.append("template format: " + t["file"])
    for lf in layer_format:
        if lf["problems"]:
            hard_fail.append(f"{lf['kind']} format: " + lf["file"])
        elif args.strict and lf["warnings"]:
            hard_fail.append(f"{lf['kind']} strict warnings: " + lf["file"])

    report = {
        "root": str(root),
        "resources_dir": str(res_dir),
        "links": links,
        "resources": resources,
        "budgets": budgets,
        "index": index,
        "template_format": template_format,
        "layer_format": layer_format,
        "summary": {"hard_failures": hard_fail, "passed": not hard_fail},
    }
    text = json.dumps(report, ensure_ascii=False, indent=2)
    if args.out:
        Path(args.out).write_text(text + "\n", encoding="utf-8")
    print(text)
    return 1 if hard_fail else 0


if __name__ == "__main__":
    sys.exit(main())
