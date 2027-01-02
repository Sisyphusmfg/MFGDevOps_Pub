---
title: Sisyphusdev_Site — Domain Index
doc_type: readme-index
domain: sisyphusdev-site
status: Active
contributed_by: Marc Dugas
last_updated: 2027-01-02
agent_grounding: true
agent_maintenance: true
authority_rank: 1
source_of_truth: true
---

# Sisyphusdev_Site — Domain Index

sisyphusdev.com is the active place to use the apps Marc builds. This domain holds the home page and app directory, the build and Worker config that publish every app, the deploy procedure, and the live status.

## Document Control

| Field | Value |
|-------|-------|
| Authority | Domain INDEX — canonical routing |
| Owner | Marc Dugas |
| Last Updated | 2027-01-02 |

## Question → authoritative document

| If the question is about… | Authoritative document | Rank |
|---------------------------|------------------------|------|
| How the site builds and deploys, preview, add an app, roll back | [`Site_Deploy_Procedure.md`](Site_Deploy_Procedure.md) *(Draft; first deploy pending)* | 1 |
| Whether the site is live, what's deployed, build failures, open items | [`Sisyphusdev_Site_Status.md`](Sisyphusdev_Site_Status.md) | 1 |
| Which apps the directory lists, and their status | [`site/public/apps.json`](site/public/apps.json) | 1 |
| How the home page gets one card per app without JavaScript | [`../../scripts/build-home.mjs`](../../scripts/build-home.mjs) | 1 |
| The /llms.txt list of apps and key pages | [`site/public/apps.json`](site/public/apps.json) for the apps, [`../../scripts/build-llms.mjs`](../../scripts/build-llms.mjs) for the file the build writes | 1 |
| Sitemaps, markdown alternates, canonical links and structured data | [`../../scripts/build-discovery.mjs`](../../scripts/build-discovery.mjs) | 1 |
| The site logo and icons, and which file to use where | [`site/public/logo.png`](site/public/logo.png) (master) · [`site/public/logo-small.png`](site/public/logo-small.png) · [`site/public/favicon.png`](site/public/favicon.png) · [`site/public/apple-touch-icon.png`](site/public/apple-touch-icon.png) | 1 |
| Which folder is served at which path | [`../../scripts/build-site.sh`](../../scripts/build-site.sh) | 1 |
| Worker name, custom domains, build command | [`../../wrangler.jsonc`](../../wrangler.jsonc) | 1 |
| The privacy notice | [`site/public/privacy.html`](site/public/privacy.html) | 1 |
| The accessibility statement | [`site/public/accessibility.html`](site/public/accessibility.html) | 1 |
| The visitor feedback form | [`site/public/feedback.html`](site/public/feedback.html) | 1 |
| Which crawlers may fetch the site, including AI crawlers, and the Content Signals preference | [`site/public/robots.txt`](site/public/robots.txt) | 1 |
| Sign-in, organizations and teams, and saved work for purpose.sisyphusdev.com: what it must do and the build plan | [`POSIWID_Design_Purpose_Accounts.md`](POSIWID_Design_Purpose_Accounts.md) | 1 |
| The purpose database schema, access rule and row-level security | [`db/migrations/0001_spaces.up.sql`](db/migrations/0001_spaces.up.sql) | 1 |
| Proving one space can't see another's data | [`db/test/isolation.sql`](db/test/isolation.sql) | 1 |
| Why one Worker, why paths, why the config is at the root, where the logo lives | [`DECISIONS.md`](DECISIONS.md) SDEV-D-01 to SDEV-D-07 *(HITL — not for grounding)* | — |

## Document register (on-disk)

| File | Date | authority_rank | Description |
|------|------|----------------|-------------|
| [`INDEX.md`](INDEX.md) | 2027-01-02 | 1 | This file — domain router |
| [`README.md`](README.md) | 2026-12-15 | — | Human onboarding |
| [`AGENTS.md`](AGENTS.md) | 2026-12-15 | — | Domain agent instructions |
| [`POSIWID_Design_Purpose_Accounts.md`](POSIWID_Design_Purpose_Accounts.md) | 2026-11-25 | 1 | Draft POSIWID design: optional sign-in (Neon Auth), personal and team spaces, Neon Postgres with row-level security, Worker `/api/*`, account approval by Marc (SDEV-D-19), decisions D1–D6 (all but D4 decided), phases P0–P6, measurable change |
| [`db/migrations/0001_spaces.up.sql`](db/migrations/0001_spaces.up.sql) | 2026-11-25 | 1 | Migration up: role `app_api`, schema `app` (organizations, members, teams, spaces, records, access requests, platform admins, audit), `can_access`, guard triggers, row-level security, least grants |
| [`db/migrations/0001_spaces.down.sql`](db/migrations/0001_spaces.down.sql) | 2026-11-25 | — | Migration down: drops schema `app` and role `app_api` (deletes data) |
| [`db/test/isolation.sql`](db/test/isolation.sql) | 2026-11-25 | 1 | Isolation tests T1–T10: personal, team, admin and anonymous access; role and last-owner guards; access requests |
| [`db/run.sh`](db/run.sh) | 2026-11-25 | — | Runs up, down or test with psql against a branch (`DATABASE_URL` from the shell) |
| [`DECISIONS.md`](DECISIONS.md) | 2026-12-03 | — | HITL *(not for grounding)*. SDEV-D-01 to -03 site basics; SDEV-D-04 one Worker and build step; SDEV-D-05 root config, Worker `mfgdevops-pub`; SDEV-D-06 logo in `site/public/`, PNG for now; SDEV-D-07 PR preview builds; SDEV-D-09 each app its own subdomain; SDEV-D-11 POSIWID and Goal as System Design and Analysis at `purpose.sisyphusdev.com`; SDEV-D-12 old paths redirect; SDEV-D-13 weekly Monday check publishes scheduled blog posts through a deploy hook; SDEV-D-14 sign-in and saved work for purpose (proposed); SDEV-D-15 to -18 own org/team tables, email code, admins see all teams, new Neon project with Hyperdrive; SDEV-D-19 Marc approves every account; SDEV-D-20 request emails to Marc |
| [`Sisyphusdev_Site_Status.md`](Sisyphusdev_Site_Status.md) | 2027-01-01 | 1 | Live state: home page, System Design and Analysis at `purpose.sisyphusdev.com` (POSIWID, POSIWID Design, Goal) and the blog at `blog.sisyphusdev.com`. 2026-12-23: local Worker serves `/feedback`, `/privacy`, `/privacy.md` and `/feedback.md`. Not on the live site until this pull request merges. Open items SDEV-OI-01 to -07 |
| [`Site_Deploy_Procedure.md`](Site_Deploy_Procedure.md) | 2027-01-01 | 1 | Procedure: how Workers Builds deploys, path and subdomain map, routing Worker, privacy notice at `/privacy`, accessibility statement at `/accessibility` and feedback form at `/feedback` on every host, homepage cards written from `apps.json` at build (MPUB-D-04), `/llms.txt` (MPUB-D-05), per-host sitemaps, markdown alternates, canonical links and JSON-LD (MPUB-D-30), preview, link check, verify, add an app, roll back. Draft |
| [`../../wrangler.jsonc`](../../wrangler.jsonc) | 2026-12-23 | 1 | Worker config at repo root (owned here): name `mfgdevops-pub`, script `Workstreams/Sisyphusdev_Site/worker/index.mjs`, build `bash scripts/build-site.sh`, assets `./dist` (binding `ASSETS`, Worker runs first), `send_email` binding `FEEDBACK_EMAIL`, custom domains `sisyphusdev.com`, `www.sisyphusdev.com`, `purpose.sisyphusdev.com`, `blog.sisyphusdev.com`, weekly Monday cron 11:15 UTC (`15 11 * * MON`, SDEV-D-13), previews, observability logs and traces (SDEV-D-21) |
| [`../../scripts/build-site.sh`](../../scripts/build-site.sh) | 2026-12-14 | 1 | Build script (owned here): copies `site/public/` to `dist/` and each listed app folder to `dist/<path>/` (`/posiwid`, `/design`, `/goals`); then runs `scripts/build-blog.mjs` for `/blog` (BLOG-D-02), `scripts/build-home.mjs` for the homepage cards (MPUB-D-04), `scripts/build-llms.mjs` for `/llms.txt` (MPUB-D-05) and `scripts/build-discovery.mjs` for sitemaps, markdown alternates, canonical links and JSON-LD (MPUB-D-30) |
| [`../../scripts/build-home.mjs`](../../scripts/build-home.mjs) | 2026-12-14 | 1 | Writes one homepage card per `apps.json` entry into `dist/index.html`, with the count and the Live, Building and Planned numbers (MPUB-D-04). Run `node --test scripts/test/build-home.test.mjs` |
| [`../../scripts/build-llms.mjs`](../../scripts/build-llms.mjs) | 2026-12-23 | 1 | Writes `dist/llms.txt` from `apps.json` and the built pages' descriptions (MPUB-D-05). Every app is listed, plus privacy, accessibility and feedback. Run `node --test scripts/test/build-llms.test.mjs` |
| [`../../scripts/build-discovery.mjs`](../../scripts/build-discovery.mjs) | 2027-01-01 | 1 | Writes one sitemap per host, a markdown alternate of the home page, `/privacy.md`, `/feedback.md`, each tool and each blog page, one canonical link and JSON-LD on each content page (MPUB-D-30). Checks that `robots.txt` keeps `User-agent: *`, `Allow: /`, the Content-Signal line, and the four Sitemap lines. Uses [`../../scripts/html-to-markdown.mjs`](../../scripts/html-to-markdown.mjs). Run `node --test scripts/test/build-discovery.test.mjs` |
| [`../../scripts/html-to-markdown.mjs`](../../scripts/html-to-markdown.mjs) | 2026-12-14 | — | Turns a built HTML page into Markdown of its visible text for the markdown alternates |
| [`../../scripts/test/build-home.test.mjs`](../../scripts/test/build-home.test.mjs) | 2027-01-02 | — | Tests for homepage card writing. Run `node --test scripts/test/build-home.test.mjs` |
| [`../../scripts/test/build-llms.test.mjs`](../../scripts/test/build-llms.test.mjs) | 2027-01-02 | — | Tests for `/llms.txt`. Run `node --test scripts/test/build-llms.test.mjs` |
| [`../../scripts/test/build-discovery.test.mjs`](../../scripts/test/build-discovery.test.mjs) | 2027-01-02 | — | Tests for sitemaps, markdown alternates, canonical links, JSON-LD, and the `robots.txt` Content-Signal line. Run `node --test scripts/test/build-discovery.test.mjs` |
| [`site/public/index.html`](site/public/index.html) | 2026-12-23 | 1 | Home page and app directory. The build fills the cards from `apps.json`. Status filters hide and show those cards. Header uses `/logo-small.png`. Footer links to `/privacy`, `/accessibility` and `/feedback` |
| [`site/public/privacy.html`](site/public/privacy.html) | 2026-12-23 | 1 | Privacy notice. Assets HTML handling serves this file at `/privacy` with status 200. Readable without JavaScript. Effective 2026-12-23. Discloses the `/feedback` form and states that CCPA/CPRA apply to sisyphusdev.com. The build writes `/privacy.md`. Footer links to `/accessibility` and `/feedback` |
| [`site/public/accessibility.html`](site/public/accessibility.html) | 2026-12-23 | 1 | Accessibility statement (MPUB-D-42). Assets HTML handling serves this file at `/accessibility` with status 200 on every host. States a WCAG 2.1 Level AA target, known limits, and a report address. Readable without JavaScript. The home list is in the HTML (MPUB-D-04); the tool forms and the status filters need JavaScript. Last reviewed 2026-12-23. Not a conformance claim |
| [`site/public/feedback.html`](site/public/feedback.html) | 2026-12-23 | 1 | Visitor feedback form. Served at `/feedback` on every host. Readable without JavaScript. The Worker injects `TURNSTILE_SITE_KEY` at request time. Fields: page or topic, message, optional reply-to email |
| [`site/public/logo.png`](site/public/logo.png) | 2026-11-22 | 1 | Master logo: Marc's `Sisyphus_MFG_DevOps_Push.png` (657×576, off-white background), same pixels, recompressed losslessly. Served at `/logo.png`. All other logo files are made from it |
| [`site/public/logo-small.png`](site/public/logo-small.png) | 2026-11-22 | 1 | 120×105 copy for page headers (shown at 40 px, sharp on high-density screens). About 16 KB instead of 379 KB |
| [`site/public/favicon.png`](site/public/favicon.png) | 2026-11-22 | 1 | 48×48 square copy for the browser tab |
| [`site/public/apple-touch-icon.png`](site/public/apple-touch-icon.png) | 2026-11-22 | 1 | 180×180 square copy for phone home screens |
| [`site/public/apps.json`](site/public/apps.json) | 2026-11-29 | 1 | App list: 3 Live (System Design and Analysis at `purpose.sisyphusdev.com`, Blog at `blog.sisyphusdev.com`, MFGDevOps_Pub), 2 Planned (IOED, AI Lab) |
| [`site/public/robots.txt`](site/public/robots.txt) | 2027-01-01 | 1 | Allows every crawler, including AI crawlers: `User-agent: *` and `Allow: /` (MPUB-D-25). `Content-Signal: search=yes, ai-input=yes, ai-train=yes` (owner decision, Jan 1, 2027), with Cloudflare's CC0 Content Signals Policy comment block. Sitemap lines point at `/sitemap.xml` on sisyphusdev.com, www, purpose and blog (MPUB-D-30). No Disallow. Served at `/robots.txt` on every host |
| [`site/public/_headers`](site/public/_headers) | 2026-12-23 | — | Sets `text/plain` on `/llms.txt` and `text/markdown` on markdown alternates, including `/privacy.md` and `/feedback.md`. The Worker sets the same types |
| [`site/public/404.html`](site/public/404.html) | 2026-12-23 | — | Not-found page, with the logo and footer links to `/privacy`, `/accessibility` and `/feedback` |
| [`worker/index.mjs`](worker/index.mjs) | 2026-12-23 | 1 | Routing Worker (SDEV-D-12): sends each app path on sisyphusdev.com to its subdomain (`/posiwid/`, `/design/`, `/goals/` → `purpose`; `/blog/` → `blog`) and opens `/` on each subdomain at its first page. Serves `/feedback` with the Turnstile site key injected, and handles `POST /feedback`. Leaves `/privacy` and `/accessibility` for assets. Serves the host's sitemap at `/sitemap.xml` and sets the content type of `/llms.txt` and `*.md` (MPUB-D-30). Its weekly `scheduled` handler POSTs the `BLOG_DEPLOY_HOOK` secret when `blog/schedule.json` shows a post is due (SDEV-D-13). A dated post can go live up to six days after its date |
| [`worker/feedback.mjs`](worker/feedback.mjs) | 2026-12-23 | 1 | Feedback handler: payload limit, per-IP rate limit, field checks, Turnstile siteverify, email through `FEEDBACK_EMAIL`. Secrets come from Worker env |
| [`worker/test/route.test.mjs`](worker/test/route.test.mjs) | 2026-12-23 | — | Tests for the routing Worker. `/privacy`, `/accessibility`, `/feedback` and `/robots.txt` stay on every host. `/sitemap.xml` is chosen per host. Run `node --test Workstreams/Sisyphusdev_Site/worker/test/route.test.mjs` |
| [`worker/test/feedback.test.mjs`](worker/test/feedback.test.mjs) | 2026-12-23 | — | Tests for GET and POST `/feedback`. Run `node --test Workstreams/Sisyphusdev_Site/worker/test/feedback.test.mjs` |

## Cross-links

| Domain | INDEX |
|--------|-------|
| Blog | [`../Blog/INDEX.md`](../Blog/INDEX.md) |
| Root | [`../../README.md`](../../README.md) |
| POSIWID_Analysis | [`../POSIWID_Analysis/INDEX.md`](../POSIWID_Analysis/INDEX.md) |
| Persona | [`../../Persona/INDEX.md`](../../Persona/INDEX.md) |
