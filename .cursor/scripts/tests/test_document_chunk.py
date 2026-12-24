#!/usr/bin/env python3
"""Unit tests for .cursor/scripts/document_chunk.py."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "document_chunk.py"
SAMPLE = """---
title: Sample
doc_type: record
status: Draft
last_updated: 2026-12-24
contributed_by: Marc Dugas
agent_grounding: false
---

# Title

Intro.

## Alpha

Alpha body.

## Beta

Beta body.
"""


class DocumentChunkTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "sample.md"
        self.path.write_text(SAMPLE, encoding="utf-8")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def run_cmd(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            text=True,
            capture_output=True,
            check=False,
        )

    def test_stats(self) -> None:
        proc = self.run_cmd("stats", str(self.path))
        self.assertEqual(proc.returncode, 0, proc.stderr)
        data = json.loads(proc.stdout)
        self.assertGreaterEqual(data["headings"], 3)
        self.assertFalse(data["navigate_recommended"])

    def test_outline_and_extract(self) -> None:
        outline = self.run_cmd("outline", str(self.path))
        self.assertEqual(outline.returncode, 0, outline.stderr)
        extract = self.run_cmd("extract", str(self.path), "--section", "Alpha")
        self.assertEqual(extract.returncode, 0, extract.stderr)
        self.assertIn("Alpha body.", extract.stdout)
        self.assertNotIn("Beta body.", extract.stdout)

    def test_split(self) -> None:
        out = Path(self.tmp.name) / "parts"
        proc = self.run_cmd("split", str(self.path), "--out-dir", str(out), "--level", "2")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        files = sorted(out.glob("*.md"))
        self.assertGreaterEqual(len(files), 2)

    def test_doctor(self) -> None:
        proc = self.run_cmd("doctor")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        data = json.loads(proc.stdout)
        self.assertIn("pandoc", data)


if __name__ == "__main__":
    unittest.main()
