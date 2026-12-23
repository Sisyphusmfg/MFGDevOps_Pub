---
title: Sisyphusdev_Site Status — Sisyphusdev_Site — live status (Status Report)
doc_type: record
status: Active
contributed_by: Marc Dugas
last_updated: 2026-12-23
agent_grounding: true
agent_maintenance: true
authority_rank: 1
source: Cloudflare API output, 2026-11-22
---

# Sisyphusdev_Site Status

| Field | Value |
|-------|-------|
| Scope | sisyphusdev.com home page, app directory, and the build that mounts each app |
| Overall status | Live (checked 2026-11-24 after PR #9): System Design and Analysis serves POSIWID and Goal at `purpose.sisyphusdev.com`, and the old paths on sisyphusdev.com redirect there. POSIWID Design is live at `/design/`, and the blog is live at `blog.sisyphusdev.com` with no posts yet |
| Next action | Confirm the redirect codes with `curl -sI https://sisyphusdev.com/posiwid/` and `curl -sI https://sisyphusdev.com/blog/` (expect `301`). Publish the first blog post (Blog domain, `Post_Template.md`) |

## POSIWID snapshot

| Question | Answer |
|----------|--------|
| What is it doing? | The DNS zone answers. Workers Builds runs on push to `main` but fails, so nothing is served |
| What is it expected to do? | Serve a home page with one card per app, plus each app at its path |
| Gap | `wrangler.jsonc` was in `Workstreams/Sisyphusdev_Site/site/`, but Workers Builds runs from the repo root, and the Worker name didn't match (`sisyphusdev-home` vs `mfgdevops-pub`) |
| Change | Root `wrangler.jsonc` named `mfgdevops-pub`, with a build step that assembles `dist/` (SDEV-D-04, SDEV-D-05) |
| Measurable change | Public apps reachable from the directory. Baseline 0 (2026-11-22). Current 0. Target 2 after this deploy (POSIWID Analysis and the MFGDevOps_Pub card). Check: `curl -sI https://sisyphusdev.com/posiwid/` returns `200`, and the Live count on the home page is 2 |

## Live state (from command output)

| Date | Check | Result |
|------|-------|--------|
| 2026-11-22 | Cloudflare API `GET /zones?name=sisyphusdev.com` | Zone `active`, Free plan, Cloudflare nameservers |
| 2026-11-22 | Cloudflare API `GET /accounts/{id}/workers/scripts` (16:58) | One Worker, `mfgdevops-pub`, created by Workers Builds. No static assets |
| 2026-11-22 | Workers Builds trigger for `mfgdevops-pub` | Repo `MFGDevOps_Pub`, branch `main`, root `/`, deploy command `npx wrangler deploy`, no build command |
| 2026-11-22 | Latest build (21:48 UTC) | `fail`. Wrangler: "Could not detect a directory containing static files" |
| 2026-11-22 | Cloudflare API `GET /accounts/{id}/workers/domains` | No custom domains attached |
| 2026-11-24 | Fetch `https://sisyphusdev.com/posiwid/` | Loads: title "POSIWID Analysis — sisyphusdev" |
| 2026-11-24 | Fetch `https://posiwid.sisyphusdev.com/` | Not reachable (no such subdomain yet) |
| 2026-11-24 | After PR #9 merged (22:0x): fetch `https://purpose.sisyphusdev.com/posiwid/` | Loads: title "POSIWID — System Design and Analysis — sisyphusdev", menu POSIWID · Goal · All apps |
| 2026-11-24 | Fetch `https://purpose.sisyphusdev.com/goals/` | Loads: title "Goal — System Design and Analysis — sisyphusdev" |
| 2026-11-24 | Fetch `https://sisyphusdev.com/posiwid/?check=2205` | Redirects to `https://purpose.sisyphusdev.com/posiwid/?check=2205`. The fetch tool reported status 302; the Worker code sends 301. Re-check with `curl -sI` |
| 2026-11-24 | After PR #11 merged: fetch `https://purpose.sisyphusdev.com/design/?check=2200` | Loads: title "POSIWID Design — System Design and Analysis — sisyphusdev", menu POSIWID · POSIWID Design · Goal · All apps |
| 2026-11-25 | After PR #12 merged: fetch `https://blog.sisyphusdev.com/?check=1025` and `/blog/?check=1025` | Both load: title "Blog — sisyphusdev", heading "Notes from the shop floor and the lab", "No posts yet. The first one is on its way." Workers Builds attached `blog.sisyphusdev.com` |
| 2026-11-26 | `curl` of HTML on sisyphusdev.com, www, purpose (`/posiwid/`, `/design/`, `/goals/`) and blog, plus a fetch of the served HTML | From this environment, `curl` of those HTML URLs returned HTTP 403 with `cf-mitigated: challenge`, script `/cdn-cgi/challenge-platform/h/g/orchestrate/chl_page/v1`, header `server: cloudflare`, and no `Set-Cookie`. `https://sisyphusdev.com/robots.txt` returned 200 (that file is not in this repo). Fetched HTML of the real pages includes Google Fonts (`fonts.googleapis.com`), a Cloudflare Web Analytics beacon (`static.cloudflareinsights.com/beacon.min.js`), and `/cdn-cgi/challenge-platform/scripts/jsd/main.js`. `wrangler.jsonc` has no observability or logpush block. A privacy notice is not deployed yet |
| 2026-11-26 | After pull request #21 merged: fetch `https://sisyphusdev.com/privacy` | HTTP 307. The Worker rewrote `/privacy` to `/privacy/index.html`, and assets HTML handling redirects that path back to `/privacy`, so the notice did not load. Fix: serve `privacy.html` at `/privacy` and do not rewrite the path |
| 2026-11-30 | `curl` of `/robots.txt` and `/sitemap.xml` on sisyphusdev.com, www, blog and purpose | From this environment those hosts are not in the network allowlist. `curl` exited 35 (`SSL_ERROR_SYSCALL`) and a fetch of the same URLs was rejected. GitHub contents API returned 404 for `Workstreams/Sisyphusdev_Site/site/public/robots.txt` (the folder lists 404.html, apple-touch-icon.png, apps.json, favicon.png, index.html, logo-small.png, logo.png, privacy.html). This pull request adds `robots.txt`. It is not on the live site until merge |
| 2026-12-08 | `curl -sI` of `https://sisyphusdev.com/` and `https://sisyphusdev.com/accessibility`; Lighthouse 12.8.2 on the live home page; local `wrangler dev` on `127.0.0.1:8787` | `curl` of both live URLs returned HTTP 403 with `cf-mitigated: challenge` and no `Set-Cookie`. Headless Chrome Lighthouse reached `https://sisyphusdev.com/`: performance 100, accessibility 100, best-practices 82 (deprecated APIs), SEO 100. Lighthouse on `https://sisyphusdev.com/accessibility` got HTTP 404, so the statement is not on the live site. Local Worker: `GET /accessibility` is 200 with the full statement and no `Set-Cookie` when `Host` is `sisyphusdev.com`, `www.sisyphusdev.com`, `purpose.sisyphusdev.com`, `blog.sisyphusdev.com`, or a preview host. `/accessibility/` is 307 to `/accessibility`. Lighthouse on the local home page and `/accessibility`: performance 100, accessibility 100, best-practices 100, SEO 100. The statement goes live on merge |
| 2026-12-14 | Local `wrangler dev` 4.173.1 on `http://127.0.0.1:8787` after `bash scripts/build-site.sh`. `curl -sI` of `/`, `/llms.txt`, `/sitemap.xml`, `/index.md`, `/privacy`, `/accessibility`, `/robots.txt`. Worker `fetch` for each production host and a preview host, reading the built files. Mobile Lighthouse 12.8.2. `curl -sI https://sisyphusdev.com/` and `/sitemap.xml` | Local paths above are HTTP 200 with no `Set-Cookie`. `/` is `text/html` and contains 5 cards, count `5 apps`, Live 3, Building 0, Planned 2, one canonical link and one JSON-LD block. `/llms.txt` is `text/plain` and names all 5 apps. `/index.md` is `text/markdown`. `/sitemap.xml` is `application/xml`: sisyphusdev.com and www 5 URLs, purpose 6, blog 10, preview host 21, and every listed URL returned 200 with no `Set-Cookie`. `robots.txt` still starts `User-agent: *` and `Allow: /`, and adds four `Sitemap:` lines. Planned filter shows IOED Explainer and AI Lab (`2 apps · Planned`); Live shows the three Live cards; All shows 5. Lighthouse mobile home: first run performance 94, accessibility 100, best-practices 100, SEO 100; second run performance 100 (the 94 was render-blocking Google Fonts, already on the page). POSIWID page: 100, 100, 100, 100. Live `curl` of both URLs returned HTTP 403 with `cf-mitigated: challenge`. These URLs are not on the live site until merge |
| 2026-12-23 | Local `wrangler dev` 4.177.0 on `http://127.0.0.1:8787` after `bash scripts/build-site.sh`. `curl` of `/feedback`, `/privacy`, `/privacy.md`, `/feedback.md`, `/sitemap.xml`, `/llms.txt` with `Host: sisyphusdev.com`. Same `/feedback` GET on www, purpose, blog and a preview host | `/feedback` is HTTP 200, `text/html`, no `Set-Cookie`, and the HTML contains the heading, labels, message field, optional reply-to field, privacy note, and the awaiting-configuration notice because `TURNSTILE_SITE_KEY` is not set locally. `/privacy` is 200 and states that CCPA/CPRA apply to sisyphusdev.com. `/privacy.md` and `/feedback.md` are 200 `text/markdown`. `/sitemap.xml` lists `/privacy`, `/privacy.md`, `/feedback` and `/feedback.md`. `/llms.txt` names Privacy and Feedback. `POST /feedback` without a Turnstile secret returns 403 JSON. An oversized POST returns 413. These paths are not on the live site until merge |

## Deploy log

| Date | Version | Command output summary | `curl -I` |
|------|---------|------------------------|-----------|
| 2026-11-22 | — | Workers Builds failed: no Wrangler config at repo root | — |
| 2026-11-26 | pending merge | Observability block added to `wrangler.jsonc` (SDEV-D-21). Takes effect on the deploy after merge; check Workers & Pages → `mfgdevops-pub` → Observability shows logs and traces | — |
| 2026-12-03 | pending merge | Cron trigger in `wrangler.jsonc` changed from daily `15 11 * * *` to weekly Monday `15 11 * * MON` (SDEV-D-13). Takes effect on the deploy after merge. Not checked live in this session | — |
| 2026-12-08 | pending merge | Accessibility statement `accessibility.html` served at `/accessibility` on every host, with a footer link beside Privacy (MPUB-D-42). Takes effect on the deploy after merge | Local `wrangler dev`: `/accessibility` 200, no `Set-Cookie`. Live URL still 404 until merge |
| 2026-12-14 | pending merge | Homepage cards, `/llms.txt`, per-host `/sitemap.xml`, markdown alternates, canonical links and JSON-LD (MPUB-D-04, MPUB-D-05, MPUB-D-30). Takes effect on the deploy after merge | Local Worker: the checks in the 2026-12-14 live-state row. Live site unchanged until merge |
| 2026-12-23 | pending merge | Feedback form at `/feedback`, `POST /feedback`, privacy notice update, `/privacy.md` and `/feedback.md`. Takes effect on the deploy after merge. Email delivery and Turnstile stay off until Marc finishes the dashboard setup | Local Worker: the checks in the 2026-12-23 live-state row. Live site unchanged until merge |

## Open items

| ID | Priority | Item | Detail |
|----|----------|------|--------|
| SDEV-OI-01 | High | First successful deploy | Fix in PR #2. Record output here |
| SDEV-OI-02 | Closed 2026-11-22 | Deploy from CI or by hand | Marc connected Workers Builds to the repo. CI deploy on push to `main` |
| SDEV-OI-04 | Medium | PR preview builds failing | Every pull-request branch build failed: `wrangler preview` needs a `previews` block. Fixed by SDEV-D-07 (PR #7). 2026-11-22: the PR #7 preview build passed (was failing on every PR branch), but its comment said "No Preview URL". `preview_urls: true` was added to PR #7, and applies from the first production deploy after merge. Check: the next PR's Cloudflare comment shows a `…workers.dev` Preview URL |
| SDEV-OI-03 | Low | Private apps behind Cloudflare Access | For work-in-progress apps. Not started |
| SDEV-OI-06 | Medium | Accounts and saved work for purpose (SDEV-D-14) | Opened 2026-11-25. Design drafted; Marc decided D1–D3 and D5 (SDEV-D-15 to -18). **P1 done 2026-11-25 18:45** (Neon API output): project `sisyphusdev-apps` (`little-silence-14430370`), AWS us-east-1, Postgres 17, default branch `main` (`br-cool-mud-bbp8240c`), database `neondb`. Neon Auth enabled (Better Auth), app name "System Design and Analysis", trusted origin `https://purpose.sisyphusdev.com`, localhost allowed. Auth URL `https://ep-long-flower-bbdjyj10.neonauth.c-15.us-east-1.aws.neon.tech/neondb/auth` (public). 18:50: sign-up closed for SDEV-D-19 (`disable_sign_up: true`, Google provider removed, `neon_auth.user` count 0). Still on: password sign-in for existing users (there are none) and the Organization plugin, both narrowed in P3. Hyperdrive waits for P2, which creates the low-privilege app role it connects as. Preview origins not trusted yet Progress: `Persona/Progress/PROGRESS_Purpose_Accounts.md` 2026-11-25 P2: schema `app` and the isolation tests pass on Neon branch `p2-schema-test` (up, test, down, up, test; 0 leftover rows). 19:33: `0001_spaces.up.sql` applied to `main` (`br-cool-mud-bbp8240c`) on Marc's go-ahead. Checks from Neon API output: 9 tables in `app`, all with row-level security (21 policies), 5 guard triggers, role `app_api` with login false, bypassrls false, superuser false. As `app_api` with no user: 0 records and 0 requests visible. Isolation tests were not run on `main` (they write test rows); they passed on the branch. 19:45: API login role `app_api_web` created by SQL (member of `app_api` only; no bypassrls; no password yet). The Console-created `app_api_login` is a `neon_superuser` member and must not be used; Marc deleted it at 20:00; `app_api_web` was recreated by SQL. 20:18: Hyperdrive `sisyphusdev-apps` (`e8716c8b72064bc19275b1b631e4c3f4`) connects as `app_api_web` to the direct host of `main`; caching on at creation; Marc turned it off at 20:24 (`caching.disabled: true`), so cached reads can't cross users under row-level security. |
| SDEV-OI-07 | Medium | Email for access requests (SDEV-D-20) | Opened 2026-11-25. 18:53, on Marc's instruction ("Turn on email routing and change my dns"): Email Routing on sisyphusdev.com `enabled: true`, status `ready`. DNS now has MX `route1/2/3.mx.cloudflare.net`, SPF `v=spf1 include:_spf.mx.cloudflare.net ~all` and DKIM `cf2024-1._domainkey`. Marc's destination address is verified (Cloudflare API output). An earlier attempt at 18:50 was blocked by the session safety check. 18:58: Marc added Worker secret `APPROVER_EMAIL` (Cloudflare API lists it, type `secret_text`; value not read). Left: the `send_email` binding in P5 |
| SDEV-OI-05 | Medium | Scheduled blog posts need a deploy hook (SDEV-D-13) | Opened 2026-11-25. Marc: in Cloudflare, Workers & Pages → `mfgdevops-pub` → Settings → Builds → Deploy Hooks, create a hook for branch `main`, then add its URL as the Worker secret `BLOG_DEPLOY_HOOK` (Settings → Variables and Secrets, type Secret). Until then a due post is logged ("BLOG_DEPLOY_HOOK secret is not set") and waits for the next merge. Check: Worker logs show "blog schedule:" once a week, on Monday at 11:15 UTC; when a post is due that day, the build history shows a build triggered by the deploy hook. A dated post can go live up to six days after its date. The weekly schedule is in this pull request and is not live until merge |
