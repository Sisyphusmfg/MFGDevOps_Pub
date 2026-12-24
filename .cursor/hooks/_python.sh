#!/usr/bin/env bash
# Sourced by the hook scripts (not registered in hooks.json).
# Sets PY to a working Python >= 3.11, or leaves it empty.
# Order: MFGDEVOPS_PYTHON (per-machine override, never committed) -> python3 -> python.
# Skips the Windows Store alias (WindowsApps), which is not a real interpreter.
PY=""
for _cand in "${MFGDEVOPS_PYTHON:-}" python3 python; do
  [ -z "$_cand" ] && continue
  _path="$(command -v "$_cand" 2>/dev/null || true)"
  [ -z "$_path" ] && continue
  case "$_path" in *WindowsApps*) continue ;; esac
  if "$_cand" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)' >/dev/null 2>&1; then
    PY="$_cand"
    break
  fi
done
unset _cand _path
export PY
