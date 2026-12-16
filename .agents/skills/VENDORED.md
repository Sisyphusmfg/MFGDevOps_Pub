---
title: Vendored agent skills
doc_type: record
status: Active
contributed_by: Marc Dugas
last_updated: 2026-12-15
agent_grounding: false
agent_maintenance: true
---

# Vendored agent skills

Vendor-maintained skills for coding agents, copied into this folder as plain files (not symlinks). This repository's own skills stay in this same folder. The site build does not copy this folder into `dist/`.

`skills-lock.json` at the repo root is the lockfile the skills CLI writes. It records each skill's source and commit for the Cloudflare skills and Vercel's `web-design-guidelines`. The ASD-STE100 skill is not in that lockfile.

## Cloudflare skills

| | |
|--|--|
| Source | https://github.com/cloudflare/skills |
| Commit | `ff191de7d903788eceaf516a514ae7d3b56b924a` |
| License | Apache-2.0. The upstream LICENSE text is [`LICENSE.cloudflare`](LICENSE.cloudflare). |
| Date | 2026-11-28 |

Installed with `npx skills add https://github.com/cloudflare/skills --skill '*' --agent cursor --copy` (project scope). All 24 skills:

`agents-sdk`, `artifacts`, `basin`, `cf-cli`, `cloudflare`, `cloudflare-app-bootstrap`, `cloudflare-email-service`, `cloudflare-one`, `cloudflare-one-migrations`, `durable-objects`, `flagship`, `frameworks-on-cloudflare`, `gateway-workers`, `k2`, `nextjs-on-cloudflare`, `sandbox-migrate-to-next`, `sandbox-next`, `sandbox-stable`, `turnstile-spin`, `web-perf`, `workers-best-practices`, `workers-development`, `workers-profiling`, `wrangler`.

## Vercel web-design-guidelines

| | |
|--|--|
| Source | https://github.com/vercel-labs/agent-skills |
| Skill | `web-design-guidelines` only |
| Commit | `5a37a6329fbad3666c3207392a6a7c0110e92efb` |
| License | MIT. The upstream README states MIT. That repository has no LICENSE file. The notice crediting Vercel is [`LICENSE.vercel-web-design-guidelines`](LICENSE.vercel-web-design-guidelines). |
| Date | 2026-11-28 |

Installed with `npx skills add https://github.com/vercel-labs/agent-skills --skill web-design-guidelines --agent cursor --copy` (project scope).

The skill bundles a snapshot of the Web Interface Guidelines at `web-design-guidelines/references/command.md`.

| | |
|--|--|
| Snapshot source | https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/command.md |
| Snapshot commit | `434b7f91364665f2f733b310ec54809bf8f37937` |
| SHA-256 | `d246b026f4f29b5823a9cc857f9edf3d2507002e055e32040cadeaf3b38e0234` |
| License | MIT, Copyright (c) 2025 Vercel Labs. The text is [`LICENSE.web-interface-guidelines`](LICENSE.web-interface-guidelines). |

The license files for the Cloudflare skills and `web-design-guidelines` sit next to the skill directories, not inside them, so a later update of those skill folders does not remove them.

## ASD-STE100

| | |
|--|--|
| Source | https://github.com/danyuchn/asd-ste100-skill |
| Skill | `asd-ste100` |
| Commit | `c5026c9e262e62bf8c500a46a195a92b2469765f` |
| Version | 0.4.1 |
| License | MIT. Copyright (c) 2026 Dustin Yuchen Teng. The text is [`asd-ste100/LICENSE`](asd-ste100/LICENSE). |
| Date | 2026-12-15 |
| Provenance | [`asd-ste100/PROVENANCE.md`](asd-ste100/PROVENANCE.md) |

Copied by hand on 2026-12-15. Not installed with `npx skills add`, and not listed in `skills-lock.json`, so `npx skills update` does not overwrite it. `SKILL.md` has a local Practical mode section (about 80% compliance) that upstream does not have. A later update must keep that section, or re-apply it after the copy. The license and the provenance note sit inside the skill folder. `.claude-plugin/` was not copied. Pointers for Claude Code and Cursor are `.claude/skills/asd-ste100/SKILL.md` and `.cursor/skills/asd-ste100/SKILL.md`.

## How to update

From the repo root:

```
npx skills check
npx skills update
```

Then open a pull request. In that pull request, set the commit SHAs and the date in this file to what the lockfile shows, and confirm the license files above are still present. The ASD-STE100 commit is set by hand. It is not in the lockfile.
