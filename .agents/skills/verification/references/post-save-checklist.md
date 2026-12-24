# Post-save verification checklist

Use after a save by **`posiwid-analyst`** or any other agent that writes a machine-first file.

## Automated

- [ ] `python3 .cursor/scripts/readme_audit.py` exits 0
- [ ] `python3 scripts/check_front_matter.py` reports 0 errors on changed files
- [ ] No unregistered `.md` files in affected domain(s)

## Metadata ([`Persona/Artifact_Metadata_Standard.md`](../../../../Persona/Artifact_Metadata_Standard.md))

- [ ] `title` present
- [ ] `contributed_by` present
- [ ] `last_updated` is `YYYY-MM-DD`
- [ ] `doc_type` is an allowed value
- [ ] `status` is Draft, Proposed, Active, Open, Closed, Superseded, or Archived
- [ ] `agent_grounding` correct for file type
- [ ] Routing file header matches [`Persona/Artifact_Metadata_Standard.md`](../../../../Persona/Artifact_Metadata_Standard.md)

## INDEX

- [ ] New artifact has document register row
- [ ] Question→doc row added when warranted
- [ ] INDEX `last_updated` front matter bumped when content changed
- [ ] No status prose duplicated in INDEX (links only)

## Forensic / POSIWID ([`posiwid-checklist.md`](../../posiwid-analysis/references/posiwid-checklist.md))

- [ ] Saved by **`posiwid-analyst`**
- [ ] `doc_type: forensic-analysis` and grounding matches [`Persona/POSIWID_Diagnostic_Grounding.md`](../../../../Persona/POSIWID_Diagnostic_Grounding.md)
- [ ] DECISIONS entry exists for unresolved choices
- [ ] INDEX rank-1 row exists for the recorded observation and gaps

## Grounding posture

- [ ] A diagnostic may be cited for the recorded observation and gaps
- [ ] Status answers do not use `DECISIONS.md` or treat a proposed change as adopted

## On failure

Report FAIL with file paths → return to saving agent. On multi-domain drift → **`readme-sync`**.
