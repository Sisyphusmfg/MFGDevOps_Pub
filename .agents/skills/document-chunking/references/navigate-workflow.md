# Navigate workflow — large documents in repo

Use when a markdown artifact is already registered and answering agents must **not** load the full body into context.

## Steps

1. **Route first** — root README → domain INDEX → authoritative artifact path
2. **Size check**
   ```bash
   python3 .cursor/scripts/document_chunk.py stats Persona/POSIWID_Method_Reference.md
   ```
   If `navigate_recommended` is true, do not read the entire file.
3. **Section inventory**
   ```bash
   python3 .cursor/scripts/document_chunk.py outline Persona/POSIWID_Method_Reference.md
   ```
4. **Match question to section** — use heading text and `line_start` / `line_end` from JSON
5. **Read targeted content**
   - Preferred: `extract --section "Facilitation"`
   - Alternative: Read tool with offset/limit from outline line numbers
6. **Cite** parent path + section heading (not a chunk file unless a split already occurred)

## Rules

- Never cite session logs or facilitation drafts for program facts
- If INDEX routes to a **parent** but question maps to one section, still cite parent + section name
- If no heading matches, read smallest enclosing section or ask the owner which part matters
- Re-run `outline` after parent file edits

## When full read is OK

- File under navigate threshold per `stats`
- User explicitly asks for full document review
- Maintenance task requires complete diff
