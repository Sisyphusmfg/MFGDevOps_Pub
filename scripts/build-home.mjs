// Write the homepage app cards into dist/index.html from apps.json (MPUB-D-04).
// apps.json stays the only list. Run from the repo root after site/public/
// has been copied to dist/:
//
//   node scripts/build-home.mjs [distDir]
//
// The page's filters then hide and show these cards. With JavaScript off,
// every card is visible and the count matches the list.

import { readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

export const STATUSES = ["Live", "Building", "Planned"];

export function escapeHtml(s) {
  return String(s)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

// Same wording as the filter script: "5 apps", "1 app", "2 apps · Live".
export function countText(n, filter = "All") {
  return `${n} ${n === 1 ? "app" : "apps"}${filter === "All" ? "" : ` · ${filter}`}`;
}

export function renderCard(app) {
  if (!app || typeof app.name !== "string" || !app.name.trim()) {
    throw new Error("build-home: an app is missing a name");
  }
  if (!STATUSES.includes(app.status)) {
    throw new Error(`build-home: "${app.name}" status must be ${STATUSES.join(", ")}`);
  }
  if (typeof app.desc !== "string") throw new Error(`build-home: "${app.name}" is missing a description`);
  if (typeof app.host !== "string") throw new Error(`build-home: "${app.name}" is missing a host`);
  const tags = Array.isArray(app.tags) ? app.tags : [];
  const tagHtml = tags.map((t) => `<li>${escapeHtml(t)}</li>`).join("");
  const cta = escapeHtml(app.cta || (app.href ? "Open" : "Coming soon"));
  const link = app.href
    ? `<a class="btn" href="${escapeHtml(app.href)}">${cta}</a>`
    : `<span class="btn off">${cta}</span>`;
  return `<article class="card"><div class="top"><span class="host">${escapeHtml(app.host)}</span><span class="status ${escapeHtml(app.status)}">${escapeHtml(app.status)}</span></div><h3>${escapeHtml(app.name)}</h3><p class="desc">${escapeHtml(app.desc)}</p><ul class="tags">${tagHtml}</ul>${link}</article>`;
}

export function renderCards(apps) {
  if (!Array.isArray(apps)) throw new Error("build-home: apps.json must be a list");
  return apps.map(renderCard).join("\n");
}

export function statusCounts(apps) {
  const n = { Live: 0, Building: 0, Planned: 0 };
  for (const app of apps) n[app.status] += 1;
  return n;
}

function replaceOnce(html, re, insert, what) {
  if (!re.test(html)) throw new Error(`build-home: ${what} not found in index.html`);
  return html.replace(re, () => insert);
}

export function applyHome(html, apps) {
  const cards = renderCards(apps);
  const n = statusCounts(apps);
  let out = html;
  out = replaceOnce(
    out,
    /<p class="count" id="count" aria-live="polite">[\s\S]*?<\/p>/,
    `<p class="count" id="count" aria-live="polite">${countText(apps.length)}</p>`,
    "#count",
  );
  out = replaceOnce(
    out,
    /<div class="grid" id="grid">\s*<\/div>/,
    `<div class="grid" id="grid">\n${cards}\n</div>`,
    "#grid",
  );
  out = out.replace(/\s*<noscript>[\s\S]*?<\/noscript>/gi, "");
  out = replaceOnce(out, /<dd id="n-live">[\s\S]*?<\/dd>/, `<dd id="n-live">${n.Live}</dd>`, "#n-live");
  out = replaceOnce(out, /<dd id="n-build">[\s\S]*?<\/dd>/, `<dd id="n-build">${n.Building}</dd>`, "#n-build");
  out = replaceOnce(out, /<dd id="n-plan">[\s\S]*?<\/dd>/, `<dd id="n-plan">${n.Planned}</dd>`, "#n-plan");
  if (out.includes("Loading…") || /needs JavaScript/i.test(out)) {
    throw new Error("build-home: the empty state is still in index.html");
  }
  if ((out.match(/<article class="card">/g) || []).length !== apps.length) {
    throw new Error("build-home: card count does not match apps.json");
  }
  return out;
}

export function buildHome(distDir) {
  const appsPath = join(distDir, "apps.json");
  const indexPath = join(distDir, "index.html");
  const apps = JSON.parse(readFileSync(appsPath, "utf8"));
  const html = applyHome(readFileSync(indexPath, "utf8"), apps);
  writeFileSync(indexPath, html);
  return apps;
}

if (process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1]) {
  const distDir = process.argv[2] || "dist";
  try {
    const apps = buildHome(distDir);
    console.log(`build-home: ${apps.length} card(s) in ${distDir}/index.html`);
  } catch (e) {
    console.error(e.message);
    process.exit(1);
  }
}
