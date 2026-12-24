---
name: Machine-first GitHub repo authoring
description: >-
  Use before creating, editing, or opening a PR in any machine-first Markdown
  GitHub repo (front matter, titles, INDEX registration, activity log, and
  pre-PR checks). Do not use to scaffold a new domain (machine-first-scaffold)
  or to settle a decision row (decision-review).
---
# Machine-first GitHub repo authoring

Use this checklist before creating, editing, or opening a pull request in any machine-first Markdown repository.

## 1. Respect the source of truth
- Markdown in Git is the single source of truth.
- All edits go through a branch and pull request against `main`.
- Never clone locally when the workspace requires a cloud-agent or API-only GitHub write path.

## 2. Read repo governance first
- Read the root `AGENTS.md` and `README.md`, the repo's metadata standard and machine-first guide (if present), and the newest entries in the repo's activity log before making edits.
- The repo's adopted decision rows and metadata standard win over any copied or background guide.
- Never edit reference-only folders unless the repo's rules allow it or the owner authorized an exception.

## 3. Write parser-safe YAML front matter
- Every new or edited Markdown file must have YAML front matter that parses cleanly with standard `yaml.safe_load`.
- Wrap any value that contains `: ` (a colon followed by a space) or starts with a YAML special character (`` ` ``, `@`, `*`, `[`, `{`, `#`, `!`, `&`, `%`, `?`, `- `) in double quotes, or use a YAML block scalar (`|` or `>`).
- Use exactly the keys, key casing, and allowed values in the repo's current metadata standard (for example snake_case `title`, `doc_type`, `status`, `last_updated`, `contributed_by`, `agent_grounding`), not older key names found in legacy files.
- Routing files (README, INDEX, DECISIONS, AGENTS) use the fixed header the standard defines.
- Change `last_updated` only when the content meaning changed; a header-only or metadata-only edit should not look like a content review.
- Never set `agent_grounding: true` or mark a document adopted unless the owner explicitly approved it (quote their words where the repo requires).

## 4. Provide a clear human-readable title
- Every new or edited document must carry a meaningful title in front matter (`title: "..."`) so indexes never fall back to a bare filename or document number.
- For numbered standards or multi-part documents, include both the identifier and the descriptive name (for example, `DOC-001 Manufacturing Bill of Process — Rev 1`).

## 5. Maintain machine-first INDEX registration
- Register every newly created file with a row in its folder's `INDEX.md` (and any domain or root routing table the repo requires for new folders, scripts, or workflows); update the row when the file changes.
- Match the folder's existing table columns and use valid relative Markdown links so automated parsers capture document metadata and links cleanly.

## 6. Log the change and state a rollback path
- Add one activity-log entry following the repo's logging standard and include the pull request URL once the PR is open.
- State a clear rollback path in the PR body (for example: revert the commit or delete the added files and their INDEX rows), plus any blast-radius line and irreversible flag the repo requires.

## 7. Verify before reporting or merging
- Run the repo's front-matter check (if present) and verify zero errors on changed files.
- Run the repo's register / INDEX audit check (if present) and verify zero missing or unregistered files.
- Inspect the full `git diff --stat`: confirm only intended files changed, no secrets appear anywhere in the tree, auto-merge is off, and no force-pushes were used.
- Merge only as the repo's current adopted merge rule allows. In this repository the owner merges. Leave the pull request open.
