#!/usr/bin/env bash
# INDEX register audit. Every run is appended to .cursor/hooks/readme_audit.log.
# When the audit finds a problem:
#   - afterFileEdit: prints the problem to stderr and exits 1.
#   - stop: prints {"followup_message": ...} on stdout and exits 0.
# A clean audit, or no usable Python, exits 0.
set -uo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
LOG="${ROOT}/.cursor/hooks/readme_audit.log"
mkdir -p "$(dirname "$LOG")"

INPUT=""
if [ ! -t 0 ]; then INPUT="$(cat || true)"; fi
EVENT="$(printf '%s' "$INPUT" | sed -n 's/.*"hook_event_name"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p' | head -1)"

. "${ROOT}/.cursor/hooks/_python.sh"
if [ -z "${PY:-}" ]; then
  echo "=== $(date -u +%Y-%m-%dT%H:%M:%SZ) skipped: no Python >= 3.11 found (set MFGDEVOPS_PYTHON) ===" >> "$LOG"
  echo "readme-audit: skipped, no Python >= 3.11 found (set MFGDEVOPS_PYTHON)" >&2
  exit 0
fi

OUT="$("$PY" "${ROOT}/.cursor/scripts/readme_audit.py" 2>&1)"
RC=$?
{
  echo "=== $(date -u +%Y-%m-%dT%H:%M:%SZ) event=${EVENT:-unknown} rc=${RC} ==="
  printf '%s\n' "$OUT"
} >> "$LOG"

if [ "$RC" -eq 0 ]; then
  exit 0
fi

SUMMARY="$(printf '%s\n' "$OUT" | grep -E '^Summary:' | tail -1)"
[ -z "$SUMMARY" ] && SUMMARY="audit exited ${RC}"
MSG="INDEX register audit failed (${SUMMARY}). Run: python3 .cursor/scripts/readme_audit.py, then fix the domain INDEX registers before finishing. Full output: .cursor/hooks/readme_audit.log"

echo "readme-audit: ${MSG}" >&2
if [ "${EVENT}" = "stop" ]; then
  "$PY" -c 'import json,sys; print(json.dumps({"followup_message": sys.argv[1]}))' "$MSG"
  exit 0
fi
exit 1
