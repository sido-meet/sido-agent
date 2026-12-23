"""Regression tests for the section quick views. Run with unittest discover."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from build_section_index import build_views
from static_check import check_section_views


class SectionViews(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def run_builder(self, *args, expected=0):
        result = subprocess.run(
            [sys.executable, "-B", str(Path(__file__).with_name("build_section_index.py")),
             "--resources", str(self.root), *args], capture_output=True)
        self.assertEqual(result.returncode, expected, result.stderr)

    def test_project_lifecycle(self):
        for i in range(10):
            for section in ("abstract", "tables"):
                folder = self.root / "papers" / f"p{i}" / section
                folder.mkdir(parents=True)
                for kind in ("example", "analysis", "strategy", "template"):
                    (folder / f"{kind}.md").write_text(
                        f"---\nid: p{i}.{section}.{kind}\nkind: {kind}\nsection: {section}\n"
                        'status: provisional\napplicability: "A | B"\ncore_pattern: compare\n'
                        "---\n# Title\n", encoding="utf-8")
        views = self.root / "by-section"
        self.run_builder("--check", expected=1)
        self.assertFalse(views.exists())
        self.run_builder()
        self.run_builder("--check")
        table = views / "tables.md"
        text = table.read_text(encoding="utf-8")
        self.assertEqual(text.count("| p"), 10)
        self.assertIn(r"compare | A \| B", text)
        self.assertIn("[p0.tables.template](../papers/p0/tables/template.md)", text)
        table.write_text(text + "stale", encoding="utf-8")
        self.assertEqual(check_section_views(self.root)["stale"], ["by-section/tables.md"])
        self.run_builder("--check", expected=1)
        for path in self.root.glob("papers/*/tables/*.md"):
            path.write_text(path.read_text(encoding="utf-8").replace("provisional", "retired"),
                            encoding="utf-8")
        self.run_builder()
        self.assertFalse(table.exists())
        self.run_builder("--check")

    def test_large_library_and_coverage(self):
        for i in range(20):
            folder = self.root / "papers" / f"paper-{i}"
            folder.mkdir(parents=True)
            (folder / "paper.md").write_text("---\nkind: paper\nsection: overview\n---", encoding="utf-8")
            for section in ("abstract", "introduction", "method", "experiments", "tables", "figures"):
                unit = folder / section
                unit.mkdir()
                for kind in ("example", "analysis", "strategy", "template"):
                    scope = {0: "source_coverage: [caption_inspected]\n",
                             1: "source_coverage:\n  figure_inspected: false\n  caption_inspected: true\n",
                             2: "source_coverage: [figure_inspected]\n"}.get(i, "")
                    (unit / f"{kind}.md").write_text(
                        f"---\nid: t{i}.{section}.{kind}\nsection: {section}\nkind: {kind}\n"
                        f"status: provisional\n{scope}---\n# Pattern {i}\n", encoding="utf-8")
        self.assertEqual(len(list(self.root.rglob("*.md"))), 500)
        page = build_views(self.root)["by-section/figures.md"]
        rows = {line.split("|")[1].strip(): line for line in page.splitlines()
                if line.startswith("| paper-")}
        self.assertEqual(len(rows), 20)
        for i in (0, 1):
            self.assertIn("题注", rows[f"paper-{i}"])
            self.assertNotIn("原图", rows[f"paper-{i}"])
        self.assertIn("原图", rows["paper-2"])
        self.assertIn("未知", rows["paper-3"])
        self.assertIn("t3.figures.template", rows["paper-3"])
        self.assertNotIn("tables.template", page)

    def test_bundled_resources(self):
        views = build_views(Path(__file__).resolve().parents[1] / "resources")
        abstract = views["by-section/abstract.md"]
        for pid in ("DPC-2604.15163", "P-ATTN-2017"):
            self.assertEqual(abstract.count("| " + pid), 1)
        self.assertIn("abstract.problem-progression.v3", abstract)
        self.assertNotIn("problem-progression-v2.md", abstract)

    def test_preserves_manual_files(self):
        index = self.root / "by-section" / "index.md"
        index.parent.mkdir()
        index.write_text("manual", encoding="utf-8")
        self.run_builder(expected=2)
        self.assertEqual(index.read_text(encoding="utf-8"), "manual")


if __name__ == "__main__":
    unittest.main()
