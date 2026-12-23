// Run: node --test Workstreams/Sisyphusdev_Site/worker/test/route.test.mjs
import { test } from "node:test";
import assert from "node:assert/strict";
import worker, { route } from "../index.mjs";

const r = (u) => route(new URL(u));

test("apex app paths move to the purpose subdomain", () => {
  assert.deepEqual(r("https://sisyphusdev.com/posiwid/"), { redirect: "https://purpose.sisyphusdev.com/posiwid/", status: 301 });
  assert.deepEqual(r("https://www.sisyphusdev.com/goals/?x=1"), { redirect: "https://purpose.sisyphusdev.com/goals/?x=1", status: 301 });
  assert.deepEqual(r("https://sisyphusdev.com/goals"), { redirect: "https://purpose.sisyphusdev.com/goals", status: 301 });
  assert.deepEqual(r("https://sisyphusdev.com/design/"), { redirect: "https://purpose.sisyphusdev.com/design/", status: 301 });
});

test("blog lives on its own subdomain", () => {
  assert.deepEqual(r("https://sisyphusdev.com/blog/first-post/"), { redirect: "https://blog.sisyphusdev.com/blog/first-post/", status: 301 });
  assert.deepEqual(r("https://blog.sisyphusdev.com/"), { redirect: "https://blog.sisyphusdev.com/blog/", status: 302 });
  assert.equal(r("https://blog.sisyphusdev.com/blog/"), null);
  assert.equal(r("https://blog.sisyphusdev.com/blog/blog.css"), null);
});

test("purpose root opens the first tool", () => {
  assert.deepEqual(r("https://purpose.sisyphusdev.com/"), { redirect: "https://purpose.sisyphusdev.com/posiwid/", status: 302 });
});

test("everything else is served as-is", () => {
  for (const u of [
    "https://sisyphusdev.com/",
    "https://sisyphusdev.com/apps.json",
    "https://sisyphusdev.com/posiwidx",
    "https://purpose.sisyphusdev.com/posiwid/",
    "https://purpose.sisyphusdev.com/goals/",
    "https://purpose.sisyphusdev.com/design/",
    "https://purpose.sisyphusdev.com/logo-small.png",
    "https://abc-mfgdevops-pub.example.workers.dev/posiwid/",
    "https://sisyphusdev.com/privacy",
    "https://www.sisyphusdev.com/privacy/",
    "https://purpose.sisyphusdev.com/privacy",
    "https://blog.sisyphusdev.com/privacy",
    "https://abc-mfgdevops-pub.example.workers.dev/privacy",
    "https://sisyphusdev.com/accessibility",
    "https://www.sisyphusdev.com/accessibility/",
    "https://purpose.sisyphusdev.com/accessibility",
    "https://blog.sisyphusdev.com/accessibility",
    "https://abc-mfgdevops-pub.example.workers.dev/accessibility",
    "https://sisyphusdev.com/feedback",
    "https://www.sisyphusdev.com/feedback/",
    "https://purpose.sisyphusdev.com/feedback",
    "https://blog.sisyphusdev.com/feedback",
    "https://abc-mfgdevops-pub.example.workers.dev/feedback",
  ]) assert.equal(r(u), null, u);
});

test("privacy reaches assets unchanged so /privacy can return the notice", async () => {
  // dist/privacy.html is served at /privacy by assets HTML handling (200).
  // Rewriting the request to /privacy/index.html makes assets redirect back
  // to /privacy, and the Worker would loop.
  const env = {
    ASSETS: { fetch: async (req) => new Response("asset:" + new URL(req.url).pathname, { status: 200 }) },
  };
  for (const u of [
    "https://sisyphusdev.com/privacy",
    "https://www.sisyphusdev.com/privacy/",
    "https://purpose.sisyphusdev.com/privacy",
    "https://blog.sisyphusdev.com/privacy",
    "https://preview.example.workers.dev/privacy",
  ]) {
    const res = await worker.fetch(new Request(u), env);
    assert.equal(res.status, 200, u);
    assert.equal(res.headers.get("location"), null, u);
    assert.equal(await res.text(), "asset:" + new URL(u).pathname, u);
  }
});

test("accessibility reaches assets unchanged so /accessibility can return the statement", async () => {
  // dist/accessibility.html is served at /accessibility by assets HTML handling (200).
  // Rewriting the request to /accessibility/index.html makes assets redirect back
  // to /accessibility, and the Worker would loop.
  const env = {
    ASSETS: { fetch: async (req) => new Response("asset:" + new URL(req.url).pathname, { status: 200 }) },
  };
  for (const u of [
    "https://sisyphusdev.com/accessibility",
    "https://www.sisyphusdev.com/accessibility/",
    "https://purpose.sisyphusdev.com/accessibility",
    "https://blog.sisyphusdev.com/accessibility",
    "https://preview.example.workers.dev/accessibility",
  ]) {
    const res = await worker.fetch(new Request(u), env);
    assert.equal(res.status, 200, u);
    assert.equal(res.headers.get("location"), null, u);
    assert.equal(await res.text(), "asset:" + new URL(u).pathname, u);
  }
});

test("robots.txt is a static file on every host", async () => {
  const env = {
    ASSETS: { fetch: async (req) => new Response("asset:" + new URL(req.url).pathname, { status: 200 }) },
  };
  for (const u of [
    "https://sisyphusdev.com/robots.txt",
    "https://www.sisyphusdev.com/robots.txt",
    "https://purpose.sisyphusdev.com/robots.txt",
    "https://blog.sisyphusdev.com/robots.txt",
    "https://abc-mfgdevops-pub.example.workers.dev/robots.txt",
  ]) {
    assert.equal(r(u), null, u);
    const res = await worker.fetch(new Request(u), env);
    assert.equal(res.status, 200, u);
    assert.equal(res.headers.get("location"), null, u);
    assert.equal(await res.text(), "asset:/robots.txt", u);
  }
});

test("markdown on an apex app path redirects, and sitemap.xml does not", async () => {
  assert.deepEqual(r("https://sisyphusdev.com/posiwid/index.md"), { redirect: "https://purpose.sisyphusdev.com/posiwid/index.md", status: 301 });
  assert.deepEqual(r("https://www.sisyphusdev.com/blog/index.md"), { redirect: "https://blog.sisyphusdev.com/blog/index.md", status: 301 });
  assert.equal(r("https://sisyphusdev.com/sitemap.xml"), null);
  assert.equal(r("https://purpose.sisyphusdev.com/sitemap.xml"), null);
  assert.equal(r("https://blog.sisyphusdev.com/llms.txt"), null);
  assert.equal(r("https://preview.example.workers.dev/index.md"), null);
});

test("sitemap.xml is one file per host, and other hosts get a filled-in copy", async () => {
  const files = {
    "/sitemaps/sisyphusdev.com.xml": "<?xml apex?>",
    "/sitemaps/www.sisyphusdev.com.xml": "<?xml www?>",
    "/sitemaps/purpose.sisyphusdev.com.xml": "<?xml purpose?>",
    "/sitemaps/blog.sisyphusdev.com.xml": "<?xml blog?>",
    "/sitemaps/preview-paths.txt": "/\n/llms.txt\n",
    "/llms.txt": "# sisyphusdev\n",
    "/index.md": "# home\n",
  };
  const env = {
    ASSETS: {
      fetch: async (req) => {
        const path = new URL(req.url).pathname;
        if (!(path in files)) return new Response("missing " + path, { status: 404 });
        return new Response(files[path], { status: 200, headers: { "content-type": "application/octet-stream" } });
      },
    },
  };
  const apex = await worker.fetch(new Request("https://sisyphusdev.com/sitemap.xml"), env);
  assert.equal(apex.status, 200);
  assert.match(apex.headers.get("content-type"), /^application\/xml/);
  assert.equal(await apex.text(), "<?xml apex?>");
  assert.equal(await (await worker.fetch(new Request("https://www.sisyphusdev.com/sitemap.xml"), env)).text(), "<?xml www?>");
  assert.equal(await (await worker.fetch(new Request("https://purpose.sisyphusdev.com/sitemap.xml"), env)).text(), "<?xml purpose?>");
  assert.equal(await (await worker.fetch(new Request("https://blog.sisyphusdev.com/sitemap.xml"), env)).text(), "<?xml blog?>");
  const preview = await worker.fetch(new Request("https://preview.example.workers.dev/sitemap.xml"), env);
  assert.match(preview.headers.get("content-type"), /^application\/xml/);
  const xml = await preview.text();
  assert.match(xml, /<loc>https:\/\/preview\.example\.workers\.dev\/<\/loc>/);
  assert.match(xml, /<loc>https:\/\/preview\.example\.workers\.dev\/llms\.txt<\/loc>/);
  const llms = await worker.fetch(new Request("https://purpose.sisyphusdev.com/llms.txt"), env);
  assert.equal(llms.status, 200);
  assert.match(llms.headers.get("content-type"), /^text\/plain/);
  const md = await worker.fetch(new Request("https://blog.sisyphusdev.com/index.md"), env);
  assert.equal(md.status, 200);
  assert.match(md.headers.get("content-type"), /^text\/markdown/);
  const moved = await worker.fetch(new Request("https://sisyphusdev.com/posiwid/index.md"), env);
  assert.equal(moved.status, 301);
  assert.equal(moved.headers.get("location"), "https://purpose.sisyphusdev.com/posiwid/index.md");
});

test("fetch hands non-redirects to ASSETS", async () => {
  const env = { ASSETS: { fetch: async (req) => new Response("asset:" + new URL(req.url).pathname) } };
  const ok = await worker.fetch(new Request("https://purpose.sisyphusdev.com/goals/"), env);
  assert.equal(await ok.text(), "asset:/goals/");
  const red = await worker.fetch(new Request("https://sisyphusdev.com/posiwid/"), env);
  assert.equal(red.status, 301);
  assert.equal(red.headers.get("location"), "https://purpose.sisyphusdev.com/posiwid/");
});

// Scheduled blog posts (BLOG-D-05, SDEV-D-13)
import { rebuildDue, checkSchedule } from "../index.mjs";

test("rebuild is due only when the next scheduled date has arrived", () => {
  assert.equal(rebuildDue({ next: "2026-12-01" }, "2026-11-30"), false);
  assert.equal(rebuildDue({ next: "2026-12-01" }, "2026-12-01"), true);
  assert.equal(rebuildDue({ next: "2026-12-01" }, "2026-12-02"), true);
  assert.equal(rebuildDue({ next: null }, "2026-12-02"), false);
  assert.equal(rebuildDue(null, "2026-12-02"), false);
});

test("checkSchedule posts the deploy hook only when due and configured", async () => {
  const assets = (body, status = 200) => ({ fetch: async () => new Response(JSON.stringify(body), { status }) });
  const calls = [];
  const realFetch = globalThis.fetch;
  globalThis.fetch = async (url, init) => { calls.push([url, init.method]); return new Response("{}", { status: 200 }); };
  const quiet = console.log, loud = console.error;
  console.log = () => {}; console.error = () => {};
  try {
    // 12:00 UTC on Dec 1 = Dec 1 in New York.
    const at = new Date("2026-12-01T12:00:00Z");
    assert.equal((await checkSchedule({ ASSETS: assets({ next: "2026-12-02" }), BLOG_DEPLOY_HOOK: "https://hook.test/x" }, at)).rebuilt, false);
    assert.equal((await checkSchedule({ ASSETS: assets({ next: "2026-12-01" }) }, at)).reason, "no hook");
    assert.equal((await checkSchedule({ ASSETS: assets({}, 404), BLOG_DEPLOY_HOOK: "https://hook.test/x" }, at)).reason, "schedule.json 404");
    assert.equal(calls.length, 0);
    assert.equal((await checkSchedule({ ASSETS: assets({ next: "2026-12-01" }), BLOG_DEPLOY_HOOK: "https://hook.test/x" }, at)).rebuilt, true);
    assert.deepEqual(calls, [["https://hook.test/x", "POST"]]);
  } finally {
    globalThis.fetch = realFetch; console.log = quiet; console.error = loud;
  }
});
