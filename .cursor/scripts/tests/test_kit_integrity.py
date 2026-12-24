"""Kit integrity: subagent/skill links resolve, hook scripts are valid, hook events are known.

Guards against silent breakage such as a subagent pointing at a skill path that
does not exist, or a hook script whose shebang is corrupt.
"""

from __future__ import annotations

import json
import re
import subprocess
import unittest
import urllib.parse
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
CURSOR = REPO_ROOT / ".cursor"

LINK_RE = re.compile(r"\]\(([^)\s]+)\)")

# Documented at https://cursor.com/docs/hooks (checked 2026-10-10).
KNOWN_HOOK_EVENTS = frozenset(
    {
        "sessionStart",
        "sessionEnd",
        "preToolUse",
        "postToolUse",
        "postToolUseFailure",
        "subagentStart",
        "subagentStop",
        "beforeShellExecution",
        "afterShellExecution",
        "beforeMCPExecution",
        "afterMCPExecution",
        "beforeReadFile",
        "afterFileEdit",
        "beforeSubmitPrompt",
        "preCompact",
        "stop",
        "afterAgentResponse",
        "afterAgentThought",
        "beforeTabFileRead",
        "afterTabFileEdit",
        "workspaceOpen",
    }
)


def _local_targets(text: str):
    for match in LINK_RE.finditer(text):
        target = match.group(1)
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target = target.split("#", 1)[0]
        if target:
            yield urllib.parse.unquote(target)


def _file_relative_sources() -> list[Path]:
    files = sorted((CURSOR / "agents").glob("*.md"))
    files += sorted((REPO_ROOT / ".agents" / "agents").glob("*.md"))
    files += sorted((CURSOR / "skills").glob("*/SKILL.md"))
    files += sorted((REPO_ROOT / ".agents" / "skills").glob("*/SKILL.md"))
    files.append(REPO_ROOT / "AGENTS.md")
    return [f for f in files if f.is_file()]


class KitLinkTests(unittest.TestCase):
    def test_agent_skill_and_root_links_resolve(self) -> None:
        broken = []
        for src in _file_relative_sources():
            for target in _local_targets(src.read_text(encoding="utf-8")):
                if not (src.parent / target).exists():
                    broken.append(f"{src.relative_to(REPO_ROOT)} -> {target}")
        self.assertEqual(broken, [], "Broken relative links:\n" + "\n".join(broken))

    def test_rule_links_resolve_from_repo_root(self) -> None:
        # Cursor rules are read in workspace context; their links are written repo-root relative.
        broken = []
        for src in sorted((CURSOR / "rules").glob("*.mdc")):
            for target in _local_targets(src.read_text(encoding="utf-8")):
                if not (REPO_ROOT / target).exists():
                    broken.append(f"{src.relative_to(REPO_ROOT)} -> {target}")
        self.assertEqual(broken, [], "Broken rule links:\n" + "\n".join(broken))


class KitHookTests(unittest.TestCase):
    def setUp(self) -> None:
        self.config = json.loads((CURSOR / "hooks.json").read_text(encoding="utf-8"))

    def test_hook_events_are_documented(self) -> None:
        unknown = sorted(set(self.config.get("hooks", {})) - KNOWN_HOOK_EVENTS)
        self.assertEqual(unknown, [], f"Unknown Cursor hook events: {unknown}")

    def test_hook_commands_exist(self) -> None:
        missing = []
        for event, entries in self.config.get("hooks", {}).items():
            for entry in entries:
                cmd = entry["command"].split()[0]
                if not (REPO_ROOT / cmd).is_file():
                    missing.append(f"{event}: {cmd}")
        self.assertEqual(missing, [], "Hook commands not found:\n" + "\n".join(missing))

    def test_hook_scripts_have_valid_shebang(self) -> None:
        bad = [
            p.name
            for p in sorted((CURSOR / "hooks").glob("*.sh"))
            if not p.read_bytes().startswith(b"#!")
        ]
        self.assertEqual(bad, [], f"Hook scripts without a valid #! first line: {bad}")

    def test_hook_scripts_are_executable_in_git(self) -> None:
        proc = subprocess.run(
            ["git", "ls-files", "-s", ".cursor/hooks"],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0 or not proc.stdout.strip():
            self.skipTest("git index not available")
        not_exec = [
            line.split("\t", 1)[1]
            for line in proc.stdout.splitlines()
            if line.endswith(".sh") and not line.startswith("100755")
        ]
        self.assertEqual(not_exec, [], f"Hook scripts not committed as 100755: {not_exec}")


if __name__ == "__main__":
    unittest.main()
