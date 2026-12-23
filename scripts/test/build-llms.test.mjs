// Run: node --test scripts/test/build-llms.test.mjs
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { KEY_PAGES, renderLlms, oneLine } from "../build-llms.mjs";

const apps = JSON.parse(readFileSync("Workstreams/Sisyphusdev_Site/site/public/apps.json", "utf8"));

test("llms.txt names every app and the key pages", () => {
  const pages = KEY_PAGES.map((page) => ({ ...page, description: `About ${page.title}.` }));
  const text = renderLlms({
    summary: "Manufacturing tools built in the open by Sisyphus Manufacturing. One card per app.",
    apps,
    pages,
  });
  assert.match(text, /^# sisyphusdev\n\n> Manufacturing tools/);
  assert.match(text, /^## Apps/m);
  assert.match(text, /^## Pages/m);
  for (const app of apps) {
    assert.match(text, new RegExp(`\\[${app.name.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}\\]\\(`));
    assert.match(text, new RegExp(oneLine(app.desc).slice(0, 40).replace(/[.*+?^${}()|[\]\\]/g, "\\$&")));
  }
  assert.match(text, /\[IOED Explainer\]\(https:\/\/sisyphusdev\.com\/#apps\): Planned\./);
  assert.match(text, /\[AI Lab\]\(https:\/\/sisyphusdev\.com\/#apps\): Planned\./);
  assert.match(text, /\[System Design and Analysis\]\(https:\/\/purpose\.sisyphusdev\.com\/\):/);
  assert.match(text, /\[MFGDevOps Public\]\(https:\/\/github\.com\/Sisyphusmfg\/MFGDevOps_Pub\):/);
  for (const title of ["Home", "Privacy", "Accessibility", "Feedback", "Blog", "POSIWID", "POSIWID Design", "Goal"]) {
    assert.match(text, new RegExp(`^- \\[${title}\\]\\(`, "m"));
  }
  assert.match(text, /https:\/\/blog\.sisyphusdev\.com\/blog\//);
  assert.match(text, /https:\/\/purpose\.sisyphusdev\.com\/posiwid\//);
  assert.match(text, /https:\/\/sisyphusdev\.com\/privacy/);
  assert.match(text, /https:\/\/sisyphusdev\.com\/accessibility/);
  assert.match(text, /https:\/\/sisyphusdev\.com\/feedback/);
});
