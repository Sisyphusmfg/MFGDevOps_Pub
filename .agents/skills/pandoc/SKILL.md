---
name: pandoc
description: Installs and uses pandoc as the preferred converter from Word, PDF, and related formats to GitHub-flavored markdown. Use when the owner mentions pandoc, Word or PDF import quality, .doc files, or missing converters on PATH. Do not use for markdown chunking of a file that is already markdown (document-chunking).
---

# Pandoc

**Pandoc** is the preferred converter to GitHub-flavored markdown. It is a **system binary** (not a Python package). Official site: https://pandoc.org/ — user guide: https://pandoc.org/MANUAL.html

Do **not** paste the full Pandoc manual into artifacts. Link to the official pages.

## When to use

- Word `.docx` / `.doc` or PDF import quality is poor without pandoc
- `.doc` conversion (python-docx cannot read `.doc`)
- The owner asks to install or verify pandoc on Windows, macOS, or Linux
- `document_chunk.py doctor` reports `pandoc.available: false`

## Check

```bash
python3 .cursor/scripts/document_chunk.py doctor
pandoc -v
```

`doctor` reports whether pandoc is available.

## Invocation

This repo calls:

```text
pandoc -f <format> -t gfm --wrap=none INPUT
```

| Input | `-f` |
|-------|------|
| `.docx` | `docx` |
| `.doc` | `doc` |
| `.pdf` | `pdf` |
| `.txt` | `plain` |
| `.md` | `markdown` |

Output is GitHub-flavored markdown (`-t gfm`) with no hard wrapping. Agents should **not** invent extra filters or PDF/LaTeX pipelines unless the owner asks.

## Install (summary)

| OS | Preferred |
|----|-----------|
| **Windows** | `winget install --source winget --exact --id JohnMacFarlane.Pandoc` then **new terminal** |
| macOS | `brew install pandoc` or the official installer |
| Linux | Latest `.deb` from the Pandoc download page, or distro package |

Restart Cursor after install so PATH updates. Details: [`references/install.md`](references/install.md)

## Fallbacks (when pandoc is missing)

| Format | Fallback |
|--------|----------|
| `.docx` | python-docx |
| `.pdf` | pymupdf (page headings) |
| `.doc` | **none** — install pandoc or save as `.docx` |

## Handoffs

| After | Next |
|-------|------|
| Pandoc installed / doctor green | Skill **document-chunking** |
| Converted markdown | Register the file in the domain INDEX |

## Official docs (do not copy)

- https://pandoc.org/
- https://pandoc.org/MANUAL.html
- https://pandoc.org/installing.html
