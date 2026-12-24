#!/usr/bin/env python3
"""Unit tests for the public skill evaluation harness."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
EVAL = REPO / "scripts" / "skill_eval"


class SkillEvalTests(unittest.TestCase):
    def test_eval_v1_runs(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            proc = subprocess.run(
                [sys.executable, str(EVAL / "eval_v1.py"), "--out", tmp],
                cwd=REPO,
                text=True,
                capture_output=True,
            )
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
            summary = json.loads((Path(tmp) / "eval_v1_summary.json").read_text(encoding="utf-8"))
            self.assertIn("verification", summary["skills"])

    def test_eval_v2_runs(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            proc = subprocess.run(
                [sys.executable, str(EVAL / "eval_v2.py"), "--out", tmp],
                cwd=REPO,
                text=True,
                capture_output=True,
            )
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
            summary = json.loads((Path(tmp) / "eval_v2_summary.json").read_text(encoding="utf-8"))
            self.assertEqual(summary["skills"]["verification"]["broken_links"], 0)

    def test_trace_runner_self_test(self) -> None:
        subprocess.run([sys.executable, str(EVAL / "fixtures" / "make_fixtures.py")], cwd=REPO, check=True)
        proc = subprocess.run(
            [sys.executable, str(EVAL / "trace_runner.py"), "--self-test"],
            cwd=REPO,
            text=True,
            capture_output=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("checks passed", proc.stdout)

    def test_no_private_prompt_bank(self) -> None:
        banks = {p.name for p in (EVAL / "prompt-banks").glob("*.json")}
        self.assertEqual(banks, {"verification.json", "decision-review.json", "research.json"})


if __name__ == "__main__":
    unittest.main()
