#!/usr/bin/env python3
"""Read-only inventory of a Markdown / Obsidian vault.

Usage:
    python3 audit_vault.py /path/to/vault

Output: JSON to stdout. No files or directories are changed.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import hashlib
import json
import os
from pathlib import Path
import re
import sys

EXCLUDED_DIRS = {
    ".obsidian", ".git", ".trash", ".venv", "__pycache__", "node_modules"
}
AMBIGUOUS = re.compile(
    r"^(?:untitled(?:\s*\d+)?|new[\s_-]*note(?:\s*\d+)?|"
    r"新建(?:文本文档|笔记)?\d*|笔记\d*|test\d*|temp\d*|"
    r"无标题\d*)$",
    re.IGNORECASE,
)
VERSION_NOISE = re.compile(r"(?:最终版|最新版|定稿版|备份\d*|副本\d*)")
HEADING = re.compile(r"(?m)^#\s+\S")
WIKILINK = re.compile(r"\[\[([^\]]+)\]\]")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
INLINE_CODE = re.compile(r"`+[^`\n]*`+")


def rel(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def note_has_properties(text: str) -> bool:
    if not text.startswith("---\n"):
        return False
    return bool(re.search(r"\n---[ \t]*(?:\n|$)", text[4:]))


def iter_wikilinks(text: str):
    """Yield note links outside fenced and indented code blocks."""
    fence = ""
    for line in text.splitlines():
        marker = FENCE.match(line)
        if fence:
            if marker and marker.group(1)[0] == fence[0] and len(marker.group(1)) >= len(fence):
                fence = ""
            continue
        if marker:
            fence = marker.group(1)
            continue
        if line.startswith("    ") or line.startswith("\t"):
            continue
        for match in WIKILINK.finditer(INLINE_CODE.sub("", line)):
            target = match.group(1).split("|", 1)[0]
            target = target.split("#", 1)[0].split("^", 1)[0].strip()
            if target:
                yield target


def wikilink_basename(target: str) -> str:
    """Return the literal filename stem without treating dots as suffixes."""
    name = target.replace("\\", "/").rstrip("/").rsplit("/", 1)[-1]
    return name[:-3] if name.casefold().endswith(".md") else name


def analyze(root: Path, max_examples: int) -> dict:
    suffixes: Counter[str] = Counter()
    top_folders: Counter[str] = Counter()
    hashes: dict[str, list[str]] = defaultdict(list)
    names: dict[str, list[str]] = defaultdict(list)
    ambiguous: list[str] = []
    versions: list[str] = []
    missing_properties: list[str] = []
    missing_heading: list[str] = []
    wikilinks: list[tuple[str, str]] = []
    io_errors: list[str] = []
    md_count = 0
    max_depth = 0

    for directory, subdirs, files in os.walk(root, followlinks=False):
        subdirs[:] = sorted(
            d for d in subdirs
            if d not in EXCLUDED_DIRS and not d.startswith(".")
            and not (Path(directory) / d).is_symlink()
        )
        for filename in sorted(files):
            path = Path(directory) / filename
            if path.is_symlink() or not path.is_file():
                continue
            relative = rel(path, root)
            parts = Path(relative).parts
            max_depth = max(max_depth, len(parts) - 1)
            top_folders[parts[0] if len(parts) > 1 else "(root)"] += 1
            extension = path.suffix.lower() or "(none)"
            suffixes[extension] += 1
            if extension != ".md":
                continue
            md_count += 1
            names[path.stem.casefold()].append(relative)
            if AMBIGUOUS.fullmatch(path.stem.strip()):
                ambiguous.append(relative)
            if VERSION_NOISE.search(path.stem):
                versions.append(relative)
            try:
                data = path.read_bytes()
                text = data.decode("utf-8-sig")
            except (OSError, UnicodeError) as exc:
                io_errors.append(f"{relative}: {type(exc).__name__}")
                continue
            # Normalize line endings before the frontmatter/heading checks.
            # Windows vaults commonly use CRLF, which previously made every
            # note look like it was missing YAML properties.
            text = text.replace("\r\n", "\n").replace("\r", "\n")
            hashes[hashlib.sha256(data).hexdigest()].append(relative)
            if not note_has_properties(text):
                missing_properties.append(relative)
            if not HEADING.search(text):
                missing_heading.append(relative)
            wikilinks.extend((relative, target) for target in iter_wikilinks(text))

    # This is only a conservative warning: aliases, media, and markdown link
    # variants require Obsidian itself to resolve with full certainty.
    targets = {n.removesuffix(".md").casefold() for n in names}
    potential_unresolved = [
        {"source": source, "target": target}
        for source, target in wikilinks
        if not (
            target.casefold().endswith(
                (".png", ".jpg", ".jpeg", ".gif", ".webp", ".pdf", ".svg",
                 ".mp3", ".mp4", ".wav", ".m4a")
            )
        )
        and wikilink_basename(target).casefold() not in targets
    ]

    duplicates = [sorted(paths) for paths in hashes.values() if len(paths) > 1]
    duplicates.sort(key=lambda x: (-len(x), x))
    collisions = [sorted(paths) for paths in names.values() if len(paths) > 1]
    collisions.sort()
    return {
        "root": str(root),
        "markdown_notes": md_count,
        "all_files": sum(suffixes.values()),
        "file_extensions": dict(sorted(suffixes.items())),
        "top_level": dict(sorted(top_folders.items())),
        "maximum_folder_depth": max_depth,
        "potentially_ambiguous_names": {
            "count": len(ambiguous), "examples": ambiguous[:max_examples]
        },
        "version_like_names": {
            "count": len(versions), "examples": versions[:max_examples]
        },
        "missing_yaml_properties": {
            "count": len(missing_properties),
            "examples": missing_properties[:max_examples],
        },
        "missing_h1_heading": {
            "count": len(missing_heading),
            "examples": missing_heading[:max_examples],
        },
        "exact_duplicate_note_groups": {
            "count": len(duplicates), "examples": duplicates[:max_examples]
        },
        "same_basename_groups": {
            "count": len(collisions), "examples": collisions[:max_examples]
        },
        "potentially_unresolved_wikilinks": {
            "count": len(potential_unresolved),
            "examples": potential_unresolved[:max_examples],
            "note": "Heuristic only; aliases and some path forms may resolve in Obsidian.",
        },
        "read_errors": io_errors[:max_examples],
        "changed_files": 0,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("vault", type=Path, help="Existing vault directory")
    parser.add_argument("--max-examples", type=int, default=15)
    args = parser.parse_args()
    root = args.vault.expanduser().resolve()
    if not root.is_dir():
        parser.error(f"Not a directory: {root}")
    if args.max_examples < 0:
        parser.error("--max-examples must not be negative")
    result = analyze(root, args.max_examples)
    json.dump(result, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
