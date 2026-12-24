---
name: document-chunking
description: Parses, outlines, extracts, and splits large markdown documents for context-safe navigation. Use when the user mentions large documents, chunking, splitting artifacts, or context limits. Do not use for Word or PDF conversion (pandoc) or for writing a research draft (research).
---

# Document chunking

Parse and chunk markdown artifacts that are already in this repository. Convert Word or PDF first with skill **pandoc**, then chunk the markdown.

## Helper script

```bash
python3 .cursor/scripts/document_chunk.py stats PATH.md
python3 .cursor/scripts/document_chunk.py outline PATH.md [--split-level 2]
python3 .cursor/scripts/document_chunk.py extract PATH.md --section "Heading text"
python3 .cursor/scripts/document_chunk.py split PATH.md --out-dir DIR --level 2
```

## Choose mode

| Mode | When | Outcome |
|------|------|---------|
| **Navigate** | Large `.md` in repo; Q&A or citation | Section map + targeted reads |
| **Split** | Converted or existing long markdown | Parts aligned to headings |

**Thresholds:** navigate > ~800 lines or ~40 KB; offer split > ~1,200 lines or on request. Run `stats` first.

## Navigate mode

1. Route via INDEX (two hops)
2. `stats` → `outline` → `extract`
3. Cite parent path + section heading

Detail: [`references/navigate-workflow.md`](references/navigate-workflow.md)

## Split mode

1. Confirm the target folder
2. `split` into parts
3. Register every part in the domain INDEX
4. Verify metadata and two-hop questions

Detail: [`references/chunking-rules.md`](references/chunking-rules.md)

## References

- [`references/chunking-rules.md`](references/chunking-rules.md)
- [`references/navigate-workflow.md`](references/navigate-workflow.md)

## Handoffs

| After | Hand off to |
|-------|-------------|
| Word or PDF conversion | Skill **pandoc** |
| Post-save | Skill **verification** |
| Bulk INDEX | Skill **readme-sync** |
