"""Build per-section cross-paper quick views for a paper-draft-skill knowledge base.

For every `section` present in the knowledge base front matter, write one small
view listing one row per paper:

    <knowledge-dir>/by-section/<section>.md
    <knowledge-dir>/by-section/index.md

Views are generated artifacts: never edit them by hand, re-run after any ingest.
`static_check.py` skips `by-section/` when validating resources (no front matter
and no index registration required) but still validates the links inside the
views and reports stale views.

Usage:
    python scripts/build_section_index.py --resources <knowledge-dir> [--check] [--quiet]

Exit code 0 = views written (or already up to date with --check),
1 = stale or missing views in --check mode.
"""
import argparse
import os
import re
import sys
from pathlib import Path

from static_check import GENERATED_VIEW_DIR as VIEW_DIR, iter_resource_docs, parse_yaml_list

SECTION_ORDER = [
    'abstract', 'introduction', 'related-work', 'preliminaries', 'method',
    'experiments', 'analysis', 'discussion', 'conclusion', 'limitations',
    'appendix', 'rebuttal', 'figures', 'tables',
]
MAX_CELL = 120


def cell(text, limit=MAX_CELL):
    """Flatten text into a single markdown table cell."""
    flat = re.sub(r'\s+', ' ', (text or '').replace('|', '\\|')).strip()
    if len(flat) > limit:
        flat = flat[: limit - 1].rstrip() + '\u2026'
    return flat or '\u2014'


def paper_id_of(path, res_dir, fm_raw, fm):
    pid = (fm.get('paper_id') or '').strip()
    if pid:
        return pid
    try:
        parts = path.relative_to(res_dir).parts
    except ValueError:
        parts = ()
    if 'papers' in parts:
        i = parts.index('papers')
        if i + 1 < len(parts):
            cand = parts[i + 1]
            return cand[:-3] if cand.lower().endswith('.md') else cand
    sources = parse_yaml_list(fm_raw.get('sources', ''))
    if sources:
        token = re.split(r'[\s\uff08(,\uff0c]', sources[0].strip())[0]
        if token:
            return token.removesuffix("-" + fm["section"])
    return path.parent.name


def title_of(body, fm):
    m = re.search(r'^#\s+(.+)$', body, re.M)
    if m:
        return m.group(1).strip()
    return (fm.get('id') or '').strip()


def rel_link(path, out_dir):
    return os.path.relpath(path, out_dir).replace(os.sep, '/')


def coverage(raw):
    """Show only explicit observations for this resource, never infer from status."""
    flags = {
        'abstract_only': '仅摘要', 'full_text': '全文', 'camera_ready': '定稿',
        'figure_inspected': '原图', 'caption_inspected': '题注',
        'table_inspected': '表格', 'appendix_inspected': '附录',
    }
    values = set(parse_yaml_list(raw))
    for key, value in re.findall(r'(?m)^\s*(\w+):\s*(true|false)\s*$', raw):
        if value == 'true':
            values.add(key)
    return '、'.join(label for key, label in flags.items() if key in values) or '未知'


def collect(res_dir):
    """Return {section: {paper_id: entry}} built from resource front matter."""
    sections = {}
    for path, fm_raw, fm, body in iter_resource_docs(res_dir):
        if fm is None:
            continue
        fm = {key: val.strip('"').strip("'") for key, val in fm.items()}
        kind = (fm.get('kind') or '').strip().lower()
        if kind not in ('template', 'strategy', 'analysis', 'example', 'paper'):
            continue
        section = (fm.get('section') or '').strip().lower()
        if not section or section == 'overview':
            continue
        if section == 'index' or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', section):
            raise ValueError(f'Invalid section {section!r} in {path.name}')
        status = (fm.get('status') or '').strip().lower()
        if status not in ('verified', 'provisional'):
            continue
        pid = paper_id_of(path, res_dir, fm_raw, fm)
        entry = sections.setdefault(section, {}).setdefault(
            pid, {'template': None, 'strategy': None, 'others': 0}
        )
        item = {
            'path': path,
            'id': (fm.get('id') or '').strip(),
            'title': fm.get('core_pattern') or title_of(body, fm),
            'applicability': (fm.get('applicability') or '').strip(),
            'budget': (fm.get('recommended_budget') or '').strip(),
            'coverage': coverage(fm_raw.get('source_coverage', '')),
            'status': status,
        }
        if kind == 'template':
            if entry['template'] is None or status == 'verified':
                entry['template'] = item
        elif kind == 'strategy':
            if entry['strategy'] is None:
                entry['strategy'] = item
        else:
            entry['others'] += 1
    return sections


def ordered_sections(sections):
    known = [s for s in SECTION_ORDER if s in sections]
    extra = sorted(s for s in sections if s not in SECTION_ORDER)
    return known + extra


def render_section(section, papers, out_dir):
    rows = []
    with_template = 0
    for pid in sorted(papers):
        entry = papers[pid]
        tpl, strat = entry['template'], entry['strategy']
        if tpl:
            with_template += 1
            pattern = cell(tpl['title'])
            applicability = cell(tpl['applicability'])
            budget = cell(tpl['budget'], 60)
            tpl_link = '[%s](%s)' % (cell(tpl['id'] or '模板'), rel_link(tpl['path'], out_dir))
        else:
            pattern = cell(strat['title']) if strat else '（无模板）'
            applicability = cell(strat['applicability']) if strat else '\u2014'
            budget = '\u2014'
            tpl_link = '\u2014'
        strat_link = '[策略](%s)' % rel_link(strat['path'], out_dir) if strat else '\u2014'
        scope = (tpl or strat or {}).get('coverage', '未知')
        rows.append('| %s | %s | %s | %s | %s | %s | %s |' % (
            cell(pid, 60), pattern, applicability, scope, budget, tpl_link, strat_link))
    lines = [
        '<!-- 由 scripts/build_section_index.py 自动生成，请勿手改；资源变更后重新生成 -->',
        '# %s · 按章节横向速查' % section,
        '',
        '一行一篇：先看「核心模式 / 适用条件」挑候选，再打开模板。共 %d 篇，其中 %d 篇有模板。' % (
            len(papers), with_template),
        '',
        '| Paper ID | 核心模式 | 适用条件 | 已核验范围 | 预算 | 模板 | 策略 |',
        '|---|---|---|---|---|---|---|',
        *rows,
        '',
        '范围取自所列模板（无模板时取策略）。未知或未列出表示需回查，题注不能证明原图布局。长文本已截断。',
        '',
    ]
    return '\n'.join(lines)


def render_index(sections):
    rows = []
    for section in ordered_sections(sections):
        papers = sections[section]
        with_template = sum(1 for e in papers.values() if e['template'])
        rows.append('| %s | %d | %d | [速查](%s.md) |' % (
            section, len(papers), with_template, section))
    lines = [
        '<!-- 由 scripts/build_section_index.py 自动生成，请勿手改 -->',
        '# 按章节横向速查索引',
        '',
        '写作时先读对应章节的速查表（每篇一行），需要细节再回到知识库 `index.md` 与具体模板。',
        '',
        '| 章节 | 论文数 | 含模板 | 速查 |',
        '|---|---:|---:|---|',
        *rows,
        '',
    ]
    return '\n'.join(lines)


def build_views(res_dir):
    """Return {path relative to res_dir: content} for every generated view."""
    res_dir = Path(res_dir)
    out_dir = res_dir / VIEW_DIR
    sections = collect(res_dir)
    views = {}
    for section in ordered_sections(sections):
        views['%s/%s.md' % (VIEW_DIR, section)] = render_section(
            section, sections[section], out_dir)
    views['%s/index.md' % VIEW_DIR] = render_index(sections)
    return views


def compare_views(res_dir, views):
    missing, stale = [], []
    for rel, content in sorted(views.items()):
        path = res_dir / rel
        if not path.is_file():
            missing.append(rel)
        elif path.read_text(encoding='utf-8') != content:
            stale.append(rel)
    unexpected = sorted(p.relative_to(res_dir).as_posix()
                        for p in (res_dir / VIEW_DIR).rglob('*.md')
                        if p.relative_to(res_dir).as_posix() not in views)
    return missing, stale, unexpected


def is_generated(path):
    return path.read_text(encoding='utf-8').startswith(
        '<!-- 由 scripts/build_section_index.py 自动生成，')


def write_views(res_dir, views):
    out_dir = res_dir / VIEW_DIR
    out_dir.mkdir(exist_ok=True)
    for rel in views:
        path = res_dir / rel
        if path.exists() and not is_generated(path):
            raise ValueError(f'Refusing to overwrite a non-generated file: {rel}')
    for rel, content in views.items():
        path = res_dir / rel
        if not path.exists() or path.read_text(encoding='utf-8') != content:
            path.write_text(content, encoding='utf-8')
    return sorted(views)


def main():
    ap = argparse.ArgumentParser(
        description='Build by-section quick views for a paper-draft-skill knowledge base.')
    ap.add_argument('--resources',
                    default=str(Path(__file__).resolve().parents[1] / 'resources'),
                    help='Knowledge base directory (default: <skill root>/resources)')
    ap.add_argument('--check', action='store_true',
                    help='Do not write; exit 1 when views are missing or stale')
    ap.add_argument('--quiet', action='store_true')
    args = ap.parse_args()

    res_dir = Path(args.resources).resolve()
    if not res_dir.is_dir():
        print('error: knowledge base directory not found: %s' % res_dir)
        return 1

    try:
        views = build_views(res_dir)
    except ValueError as exc:
        ap.error(str(exc))
    missing, stale, unexpected = compare_views(res_dir, views)
    if args.check:
        if not args.quiet:
            print('checked %d view files under %s' % (len(views), res_dir / VIEW_DIR))
            for rel in missing:
                print('  missing: %s' % rel)
            for rel in stale:
                print('  stale:   %s' % rel)
            for rel in unexpected:
                print('  unexpected: ' + rel)
            if not (missing or stale or unexpected):
                print('  up to date')
        return 1 if (missing or stale or unexpected) else 0

    try:
        written = write_views(res_dir, views)
    except ValueError as exc:
        ap.error(str(exc))
    for rel in unexpected:
        path = res_dir / rel
        if is_generated(path):
            path.unlink()
        else:
            print('Unrecognized file preserved: ' + rel, file=sys.stderr)
    if not args.quiet:
        print('wrote %d view files under %s' % (len(written), res_dir / VIEW_DIR))
        for rel in written:
            print('  ' + rel)
    return int(any((res_dir / rel).exists() for rel in unexpected))


if __name__ == '__main__':
    sys.exit(main())
