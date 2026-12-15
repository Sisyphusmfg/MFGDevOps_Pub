// Run: node --test scripts/test/build-home.test.mjs
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { applyHome, countText, renderCard } from "../build-home.mjs";

const indexPath = "Workstreams/Sisyphusdev_Site/site/public/index.html";
const apps = JSON.parse(readFileSync("Workstreams/Sisyphusdev_Site/site/public/apps.json", "utf8"));

test("count wording matches the filter script", () => {
  assert.equal(countText(5), "5 apps");
  assert.equal(countText(1), "1 app");
  assert.equal(countText(2, "Live"), "2 apps · Live");
  assert.equal(countText(0, "Building"), "0 apps · Building");
});

test("a card is the same shape the filter script draws", () => {
  const live = renderCard(apps[0]);
  assert.match(live, /<article class="card">/);
  assert.match(live, /<span class="host">purpose\.sisyphusdev\.com<\/span>/);
  assert.match(live, /<span class="status Live">Live<\/span>/);
  assert.match(live, /<h3>System Design and Analysis<\/h3>/);
  assert.match(live, /<a class="btn" href="https:\/\/purpose\.sisyphusdev\.com\/">Open the app<\/a>/);
  assert.match(live, /<li>Method<\/li>/);
  const planned = renderCard(apps.find((a) => a.name === "IOED Explainer"));
  assert.match(planned, /<span class="btn off">Coming soon<\/span>/);
  assert.doesNotMatch(planned, /<a /);
});

test("text from apps.json is escaped", () => {
  const html = renderCard({
    name: "A & B",
    host: "x.test",
    status: "Planned",
    desc: `<script>alert("x")</script>`,
    tags: ["Q&A"],
    href: "",
    cta: "Soon",
  });
  assert.match(html, /A &amp; B/);
  assert.match(html, /&lt;script&gt;/);
  assert.match(html, /Q&amp;A/);
  assert.doesNotMatch(html, /<script>/);
});

test("the built home page lists every app and drops the empty state", () => {
  const source = readFileSync(indexPath, "utf8");
  assert.match(source, /Loading…/);
  const html = applyHome(source, apps);
  assert.equal((html.match(/<article class="card">/g) || []).length, apps.length);
  assert.match(html, /<p class="count" id="count" aria-live="polite">5 apps<\/p>/);
  assert.match(html, /<dd id="n-live">3<\/dd>/);
  assert.match(html, /<dd id="n-build">0<\/dd>/);
  assert.match(html, /<dd id="n-plan">2<\/dd>/);
  for (const app of apps) assert.match(html, new RegExp(`<h3>${app.name.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}</h3>`));
  assert.doesNotMatch(html, /Loading…/);
  assert.doesNotMatch(html, /needs JavaScript/i);
  assert.doesNotMatch(html, /<noscript>/i);
  assert.match(html, /data-f="All"/);
  assert.match(html, /function showFiltered/);
  assert.match(html, /\.card\[hidden\] \{\s*display:\s*none;\s*\}/);
});

test("a status outside Live, Building and Planned stops the build", () => {
  assert.throws(() => renderCard({ name: "X", host: "x", status: "Soon", desc: "d", tags: [] }), /status must be/);
});
