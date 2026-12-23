"""Read-only manuscript review hints. No LaTeX execution or automatic corrections."""
import argparse
import bisect
import re
from pathlib import Path


# Preserve offsets for source locations. Keep prose in captions and formatting commands.
SKIP = re.compile(
    r"(?<!\\)%[^\n]*|\\begin\{(verbatim\*?|lstlisting|minted|equation\*?|align\*?|"
    r"gather\*?|multline\*?|displaymath|math)\}.*?\\end\{\1\}"
    r"|\$\$.*?\$\$|(?<!\\)\$(?!\$).*?(?<!\\)\$|\\\(.*?\\\)|\\\[.*?\\\]"
    r"|\\(?:label|ref|eqref|pageref|url|includegraphics|input|include|bibliography|"
    r"bibliographystyle|usepackage|documentclass|begin|end)(?:\[[^]]*\])?\{[^{}]*\}",
    re.S,
)
CITE = re.compile(r"\\(?:cite[tp]?|parencite|textcite)\*?(?:\[[^]]*\]){0,2}\{([^{}]*)\}")
RULES = [
    ("repeat", re.compile(r"\b([a-z]+)(?:[ \t]+|[ \t]*\n[ \t]*)\1\b", re.I)),
    ("placeholder", re.compile(r"\b(?:TODO|FIXME|TBD|XXX)\b|\?\?")),
    ("punctuation", re.compile(r"[,;:]{2,}|(?<!\.)\.\.(?!\.)")),
    ("plain-use", re.compile(r"\b(?:leverag(?:e[ds]?|ing)|utiliz(?:e[ds]?|ing)|harness(?:es|ed|ing)?)\b", re.I)),
    ("plain-help", re.compile(r"\bfacilitat(?:e[ds]?|ing)\b", re.I)),
    ("evidence", re.compile(r"\b(?:consistently|significantly|robustly|substantially|universally)\b", re.I)),
]


def scan(source, terms=()):
    starts = [0] + [m.end() for m in re.finditer("\n", source)]
    hits = []

    def add(offset, code, snippet):
        hits.append((bisect.bisect_right(starts, offset), code, " ".join(snippet.split())[:100]))

    # Literal lookup deliberately includes formulas and comments for human comparison.
    lines = source.split("\n")
    for number, line in enumerate(lines):
        offsets = [line.index(term) for term in terms if term and term in line]
        if offsets:
            start = max(0, min(offsets) - 35)
            hits.append((number + 1, "location", line[start:].strip()))

    def mask(m):
        return re.sub(r"[^\n]", " ", m[0])

    text = SKIP.sub(mask, source)
    for m in CITE.finditer(text):
        if len({key.strip() for key in m[1].split(",") if key.strip()}) > 5:
            add(m.start(), "citation-density", m[0])
    text = CITE.sub(mask, text)
    for code, regex in RULES:
        for m in regex.finditer(text):
            add(m.start(), code, m[0])
    for m in re.finditer(r"[^.!?\n]+(?:\n(?!\s*\n)[^.!?\n]+)*", text):
        words = list(re.finditer(r"(?<!\\)\b[A-Za-z]+(?:-[A-Za-z]+)*\b", m[0]))
        if len(words) > 40:
            add(m.start() + words[0].start(), "long-sentence", m[0])
    return sorted(hits)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    parser.add_argument("--find", action="append", default=[], help="Literal term or formula fragment to locate")
    args = parser.parse_args()
    for path in args.files:
        try:
            source = path.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeError) as exc:
            parser.error(str(exc))
        for line, code, snippet in scan(source, args.find):
            print(f"{path}:{line} [{code}] {snippet}")


if __name__ == "__main__":
    main()
