---
Contributed By: Marc Dugas
Last Updated: 2026-11-28
Document Type: Record
doc_type: record
Status: Active
agent_grounding: false
agent_maintenance: true
Source: https://github.com/cloudflare/skills at ff191de7d903788eceaf516a514ae7d3b56b924a; https://github.com/vercel-labs/agent-skills at 5a37a6329fbad3666c3207392a6a7c0110e92efb
---

# Vendored agent skills

Vendor-maintained skills for coding agents, copied into this folder on 2026-11-28. They are plain files (not symlinks). This repository's own skills stay in this same folder. The site build does not copy this folder into `dist/`.

`skills-lock.json` at the repo root is the lockfile the skills CLI writes. It records each skill's source and commit.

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

The license files sit next to the skill directories, not inside them, so a later update of a skill folder does not remove them.

## How to update

From the repo root:

```
npx skills check
npx skills update
```

Then open a pull request. In that pull request, set the commit SHAs and the date in this file to what the lockfile shows, and confirm the license files above are still present.
