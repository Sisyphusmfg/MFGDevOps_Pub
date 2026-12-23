// Write dist/llms.txt from apps.json and the built pages (MPUB-D-05).
// llmstxt.org shape: H1, a blockquote summary, then sections of Markdown links.
// Run from the repo root after the home page, apps and blog are in dist/:
//
//   node scripts/build-llms.mjs [distDir]

import { readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

// Key pages named by MPUB-D-05, plus the home page. Descriptions are read
// from each built page's meta description so this file cannot drift from them.
export const KEY_PAGES = [
  { file: "index.html", url: "https://sisyphusdev.com/", title: "Home" },
  { file: "privacy.html", url: "https://sisyphusdev.com/privacy", title: "Privacy" },
  { file: "accessibility.html", url: "https://sisyphusdev.com/accessibility", title: "Accessibility" },
  { file: "feedback.html", url: "https://sisyphusdev.com/feedback", title: "Feedback" },
  { file: "blog/index.html", url: "https://blog.sisyphusdev.com/blog/", title: "Blog" },
  { file: "posiwid/index.html", url: "https://purpose.sisyphusdev.com/posiwid/", title: "POSIWID" },
  { file: "design/index.html", url: "https://purpose.sisyphusdev.com/design/", title: "POSIWID Design" },
  { file: "goals/index.html", url: "https://purpose.sisyphusdev.com/goals/", title: "Goal" },
];

// A planned app has no public URL yet. The link goes to its card on the home page.
export const PLANNED_APP_URL = "https://sisyphusdev.com/#apps";

export function oneLine(s) {
  return String(s).replace(/\s+/g, " ").trim();
}

export function metaDescription(html, file) {
  const m = html.match(/<meta\s+name="description"\s+content="([^"]*)"/i);
  if (!m || !m[1].trim()) throw new Error(`build-llms: ${file} has no meta description`);
  return oneLine(m[1].replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"'));
}

function linkLine(title, url, description) {
  const name = oneLine(title).replace(/\[/g, "").replace(/\]/g, "");
  return `- [${name}](${url}): ${oneLine(description)}`;
}

export function renderLlms({ summary, apps, pages }) {
  if (!Array.isArray(apps) || apps.length === 0) throw new Error("build-llms: apps.json has no apps");
  const appLines = apps.map((app) => {
    if (!app.name || !app.desc) throw new Error("build-llms: an app is missing a name or description");
    const url = app.href ? app.href : PLANNED_APP_URL;
    const desc = app.href ? app.desc : `Planned. ${oneLine(app.desc)}`;
    return linkLine(app.name, url, desc);
  });
  const pageLines = pages.map((page) => linkLine(page.title, page.url, page.description));
  return [
    "# sisyphusdev",
    "",
    `> ${oneLine(summary)}`,
    "",
    "Generated from apps.json when the site is built. Adding an app is one entry in that file.",
    "",
    "## Apps",
    "",
    ...appLines,
    "",
    "## Pages",
    "",
    ...pageLines,
    "",
  ].join("\n");
}

export function buildLlms(distDir) {
  const apps = JSON.parse(readFileSync(join(distDir, "apps.json"), "utf8"));
  const home = readFileSync(join(distDir, "index.html"), "utf8");
  const summary = metaDescription(home, "index.html");
  const pages = KEY_PAGES.map((page) => {
    const html = readFileSync(join(distDir, page.file), "utf8");
    return { ...page, description: metaDescription(html, page.file) };
  });
  const text = renderLlms({ summary, apps, pages });
  for (const app of apps) {
    if (!text.includes(app.name)) throw new Error(`build-llms: ${app.name} is missing from llms.txt`);
  }
  writeFileSync(join(distDir, "llms.txt"), text);
  return text;
}

if (process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1]) {
  const distDir = process.argv[2] || "dist";
  try {
    const text = buildLlms(distDir);
    console.log(`build-llms: ${text.split("\n").filter((l) => l.startsWith("- ")).length} link(s) in ${distDir}/llms.txt`);
  } catch (e) {
    console.error(e.message);
    process.exit(1);
  }
}
