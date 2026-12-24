#!/usr/bin/env bash
# Fast-forward the working tree to origin/<current-branch> so INDEX routes match Git.
# Used by Cloud Agent environment.json `start` and safe to run locally.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"

if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  exit 0
fi

git fetch origin --prune 2>/dev/null || true

branch="$(git rev-parse --abbrev-ref HEAD)"
if [ "$branch" = "HEAD" ]; then
  branch="main"
fi

if git show-ref --verify --quiet "refs/remotes/origin/${branch}"; then
  git merge --ff-only "origin/${branch}" 2>/dev/null || true
fi

exit 0
