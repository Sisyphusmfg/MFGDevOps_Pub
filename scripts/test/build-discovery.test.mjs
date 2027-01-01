// Run: node --test scripts/test/build-discovery.test.mjs
import { test } from "node:test";
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { readFileSync, readdirSync, statSync } from "node:fs";
import { join, relative, sep } from "node:path";
import { htmlToMarkdown } from "../html-to-markdown.mjs";
import { fileForPath } from "../build-discovery.mjs";
import { route } from "../../Workstreams/Sisyphusdev_Site/worker/index.mjs";

test("html becomes markdown of the visible text", () => {
  const md = htmlToMarkdown(`<!doctype html><body>
    <h1>Hello</h1>
    <p>A <strong>bold</strong> word and <a href="/privacy">Privacy</a>.</p>
    <ul><li>One</li><li>Two</li></ul>
    <p hidden>Secret</p>
    <script>if (a < b) { document.write("<h1>nope</h1>"); }</script>
    <pre><code>keep  spaces</code></pre>
  </body>`);
  assert.match(md, /^# Hello\n/);
  assert.match(md, /A \*\*bold\*\* word and \[Privacy\]\(\/privacy\)\./);
  assert.match(md, /- One\n- Two/);
  assert.match(md, /```\nkeep  spaces\n```/);
  assert.doesNotMatch(md, /Secret/);
  assert.doesNotMatch(md, /nope/);
  assert.doesNotMatch(md, /<script>/);
});

function walk(dir, out = []) {
  for (const name of readdirSync(dir)) {
    const path = join(dir, name);
    if (statSync(path).isDirectory()) walk(path, out);
    else out.push(path);
  }
  return out;
}

function locs(xml) {
  return [...xml.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]);
}

test("the build emits cards, llms.txt, sitemaps, markdown, canonical links and JSON-LD", () => {
  execFileSync("bash", ["scripts/build-site.sh"], { stdio: "pipe" });
  const apps = JSON.parse(readFileSync("dist/apps.json", "utf8"));
  const home = readFileSync("dist/index.html", "utf8");
  assert.equal((home.match(/<article class="card">/g) || []).length, apps.length);
  assert.match(home, new RegExp(`<p class="count" id="count" aria-live="polite">${apps.length} apps</p>`));
  assert.doesNotMatch(home, /Loading…/);
  assert.doesNotMatch(home, /needs JavaScript/i);
  assert.doesNotMatch(home, /<noscript>/i);
  const live = apps.filter((a) => a.status === "Live").length;
  const building = apps.filter((a) => a.status === "Building").length;
  const planned = apps.filter((a) => a.status === "Planned").length;
  assert.match(home, new RegExp(`<dd id="n-live">${live}</dd>`));
  assert.match(home, new RegExp(`<dd id="n-build">${building}</dd>`));
  assert.match(home, new RegExp(`<dd id="n-plan">${planned}</dd>`));

  const llms = readFileSync("dist/llms.txt", "utf8");
  assert.match(llms, /^# sisyphusdev\n\n> /);
  for (const app of apps) assert.ok(llms.includes(`[${app.name}](`), app.name);
  for (const page of ["Privacy", "Accessibility", "Feedback", "Blog", "POSIWID", "POSIWID Design", "Goal"]) {
    assert.match(llms, new RegExp(`^- \\[${page}\\]\\(`, "m"));
  }

  const robots = readFileSync("dist/robots.txt", "utf8");
  assert.match(robots, /^User-agent: \*$/m);
  assert.match(robots, /^Allow: \/$/m);
  assert.match(robots, /^Content-Signal: search=yes, ai-input=yes, ai-train=yes$/m);
  assert.doesNotMatch(robots, /Disallow/i);
  for (const host of ["sisyphusdev.com", "www.sisyphusdev.com", "purpose.sisyphusdev.com", "blog.sisyphusdev.com"]) {
    assert.ok(robots.includes(`Sitemap: https://${host}/sitemap.xml`), host);
  }

  const apex = locs(readFileSync("dist/sitemaps/sisyphusdev.com.xml", "utf8"));
  const www = locs(readFileSync("dist/sitemaps/www.sisyphusdev.com.xml", "utf8"));
  assert.deepEqual(www, apex.map((u) => u.replace("https://sisyphusdev.com", "https://www.sisyphusdev.com")));
  const purpose = locs(readFileSync("dist/sitemaps/purpose.sisyphusdev.com.xml", "utf8"));
  const blog = locs(readFileSync("dist/sitemaps/blog.sisyphusdev.com.xml", "utf8"));
  const all = [...apex, ...www, ...purpose, ...blog];
  assert.ok(all.length > 0);
  for (const loc of all) {
    assert.equal(route(new URL(loc)), null, loc);
    assert.equal(readFileSync(join("dist", fileForPath(new URL(loc).pathname)), "utf8").length > 0, true, loc);
  }
  assert.ok(!apex.some((u) => u.includes("/posiwid/")));
  assert.ok(!purpose.some((u) => u.endsWith("purpose.sisyphusdev.com/")));
  assert.ok(!blog.some((u) => u.endsWith("blog.sisyphusdev.com/")));
  assert.ok(purpose.some((u) => u.endsWith("/posiwid/")));
  assert.ok(blog.some((u) => u.endsWith("/blog/")));
  assert.ok(apex.includes("https://sisyphusdev.com/llms.txt"));
  assert.ok(apex.includes("https://sisyphusdev.com/feedback"));
  assert.ok(apex.includes("https://sisyphusdev.com/feedback.md"));
  const feedbackHtml = readFileSync("dist/feedback.html", "utf8");
  assert.match(feedbackHtml, /rel="alternate" type="text\/markdown" href="\/feedback.md"/);
  assert.match(readFileSync("dist/feedback.md", "utf8"), /^# Feedback$/m);
  assert.ok(apex.includes("https://sisyphusdev.com/privacy.md"));
  const privacyHtml = readFileSync("dist/privacy.html", "utf8");
  assert.match(privacyHtml, /rel="alternate" type="text\/markdown" href="\/privacy.md"/);
  const privacyMd = readFileSync("dist/privacy.md", "utf8");
  assert.match(privacyMd, /CCPA\/CPRA\), applies to sisyphusdev\.com/);
  assert.match(privacyMd, /lawyer review/);
  assert.match(privacyMd, /Louisiana's state privacy act, effective January 1, 2027/);
  assert.match(privacyMd, /Oklahoma's state privacy act, effective January 1, 2027/);
  assert.match(privacyMd, /Alabama's state privacy act, effective May 1, 2027/);
  assert.doesNotMatch(privacyMd, /not a statement about whether any particular state law applies/);

  const htmlFiles = walk("dist").filter((p) => p.endsWith(".html"));
  for (const file of htmlFiles) {
    const html = readFileSync(file, "utf8");
    const canonicals = html.match(/rel="canonical"/g) || [];
    const blocks = [...html.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)];
    if (file.endsWith(`${sep}404.html`) || file.endsWith("/404.html")) {
      assert.equal(canonicals.length, 0, file);
      assert.equal(blocks.length, 0, file);
      continue;
    }
    assert.equal(canonicals.length, 1, file);
    assert.equal(blocks.length, 1, file);
    const data = JSON.parse(blocks[0][1]);
    assert.equal(data["@context"], "https://schema.org");
    const rel = relative("dist", file).split(sep).join("/");
    if (rel === "index.html") assert.ok(data["@graph"].some((n) => n["@type"] === "WebSite"));
    if (rel === "posiwid/index.html") assert.equal(data["@type"], "WebApplication");
    if (rel === "blog/index.html") assert.equal(data["@type"], "Blog");
    if (/^blog\/[^/]+\/index\.html$/.test(rel)) assert.equal(data["@type"], "BlogPosting");
    if (html.includes('rel="alternate" type="text/markdown"')) {
      const href = html.match(/rel="alternate" type="text\/markdown" href="([^"]+)"/)[1];
      assert.equal(readFileSync(join("dist", fileForPath(href)), "utf8").includes("# "), true, href);
    }
  }

  const homeMd = readFileSync("dist/index.md", "utf8");
  for (const app of apps) assert.ok(homeMd.includes(app.name), app.name);
  assert.match(readFileSync("dist/posiwid/index.md", "utf8"), /What is the system doing\?/);
  assert.match(readFileSync("dist/design/index.md", "utf8"), /What are the expectations\?/);
  assert.match(readFileSync("dist/goals/index.md", "utf8"), /APPROVE/);
  const postMd = readFileSync("dist/blog/from-readme-to-rulebook/index.md", "utf8");
  assert.match(postMd, /Every programming class teaches the same habit/);
  assert.match(postMd, /This post was written with AI assistance/);

  const siteHosts = new Set(["sisyphusdev.com", "www.sisyphusdev.com", "purpose.sisyphusdev.com", "blog.sisyphusdev.com"]);
  const broken = [];
  for (const file of walk("dist")) {
    if (!file.endsWith(".html") && !file.endsWith(".md") && !file.endsWith(".txt")) continue;
    if (file.includes(`${sep}sitemaps${sep}`)) continue;
    const text = readFileSync(file, "utf8").replace(/<script[\s\S]*?<\/script>/gi, "").replace(/<style[\s\S]*?<\/style>/gi, "");
    const hrefs = new Set();
    for (const m of text.matchAll(/href="([^"]+)"/g)) hrefs.add(m[1]);
    for (const m of text.matchAll(/\[[^\]]+\]\(([^)\s]+)\)/g)) hrefs.add(m[1]);
    for (const href of hrefs) {
      if (!href || href.startsWith("#") || href.startsWith("mailto:")) continue;
      let path = "";
      if (href.startsWith("/") && !href.startsWith("//")) path = href;
      else if (href.startsWith("https://") || href.startsWith("http://")) {
        let url;
        try { url = new URL(href); } catch { broken.push(`${relative("dist", file)} ${href}`); continue; }
        if (!siteHosts.has(url.hostname)) continue;
        const decision = route(url);
        path = decision ? new URL(decision.redirect).pathname : url.pathname;
      } else {
        broken.push(`${relative("dist", file)} ${href}`);
        continue;
      }
      path = path.split("#")[0].split("?")[0];
      if (!path) continue;
      try {
        readFileSync(join("dist", fileForPath(path)));
      } catch {
        broken.push(`${relative("dist", file)} ${href}`);
      }
    }
  }
  assert.deepEqual(broken, []);
});
