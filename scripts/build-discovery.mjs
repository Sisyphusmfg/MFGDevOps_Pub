// Sitemaps, markdown alternates, canonical links and JSON-LD (MPUB-D-30).
// Run from the repo root after the home page, apps, blog and llms.txt are in dist/:
//
//   node scripts/build-discovery.mjs [distDir]
//
// One sitemap per host, because the Worker sends app paths to purpose and the
// blog and opens each of those hosts at its first page. A preview host serves
// every path, so dist/sitemaps/preview-paths.txt lists the union and the Worker
// fills in that host. The 404 page is a template for missing URLs, so it has
// no canonical and is not listed.

import { existsSync, mkdirSync, readdirSync, readFileSync, statSync, writeFileSync } from "node:fs";
import { join, relative, sep } from "node:path";
import { fileURLToPath } from "node:url";
import { htmlToMarkdown } from "./html-to-markdown.mjs";
import { sitemapXml } from "../Workstreams/Sisyphusdev_Site/worker/index.mjs";

export const SITEMAP_HOSTS = [
  "sisyphusdev.com",
  "www.sisyphusdev.com",
  "purpose.sisyphusdev.com",
  "blog.sisyphusdev.com",
];

const ORG = { "@type": "Organization", name: "Sisyphus Manufacturing", url: "https://sisyphusmfg.com" };

function htmlFiles(distDir) {
  const out = [];
  const walk = (dir) => {
    for (const name of readdirSync(dir)) {
      if (name === "sitemaps") continue;
      const path = join(dir, name);
      if (statSync(path).isDirectory()) walk(path);
      else if (name.endsWith(".html")) out.push(relative(distDir, path).split(sep).join("/"));
    }
  };
  walk(distDir);
  return out.sort();
}

export function kindOf(rel) {
  if (rel === "index.html") return "home";
  if (rel === "privacy.html" || rel === "accessibility.html" || rel === "feedback.html") return "webpage";
  if (rel === "404.html") return "skip";
  if (rel === "posiwid/index.html" || rel === "design/index.html" || rel === "goals/index.html") return "app";
  if (rel === "blog/index.html") return "blog";
  if (/^blog\/[^/]+\/index\.html$/.test(rel)) return "post";
  throw new Error(`build-discovery: unexpected page ${rel}`);
}

export function canonicalUrl(rel) {
  if (rel === "404.html") return null;
  if (rel === "index.html") return "https://sisyphusdev.com/";
  if (rel === "privacy.html") return "https://sisyphusdev.com/privacy";
  if (rel === "accessibility.html") return "https://sisyphusdev.com/accessibility";
  if (rel === "feedback.html") return "https://sisyphusdev.com/feedback";
  if (rel === "posiwid/index.html") return "https://purpose.sisyphusdev.com/posiwid/";
  if (rel === "design/index.html") return "https://purpose.sisyphusdev.com/design/";
  if (rel === "goals/index.html") return "https://purpose.sisyphusdev.com/goals/";
  if (rel === "blog/index.html") return "https://blog.sisyphusdev.com/blog/";
  const post = rel.match(/^blog\/([^/]+)\/index\.html$/);
  if (post) return `https://blog.sisyphusdev.com/blog/${post[1]}/`;
  throw new Error(`build-discovery: no canonical for ${rel}`);
}

export function publicPath(rel) {
  if (rel === "index.html") return "/";
  if (rel.endsWith("/index.html")) return `/${rel.slice(0, -"index.html".length)}`;
  if (rel.endsWith(".html")) return `/${rel.slice(0, -".html".length)}`;
  throw new Error(`build-discovery: no public path for ${rel}`);
}

// Markdown for the home page, each tool, the blog index and each post.
export function markdownPath(rel) {
  const kind = kindOf(rel);
  if (kind === "skip") return null;
  if (rel === "feedback.html") return "/feedback.md";
  if (rel === "privacy.html") return "/privacy.md";
  if (kind === "webpage") return null;
  if (rel === "index.html") return "/index.md";
  return `${publicPath(rel)}index.md`;
}

export function hostsForPath(p) {
  if (p === "/" || p === "/index.md" || p === "/privacy" || p === "/privacy.md" || p === "/accessibility" || p === "/feedback" || p === "/feedback.md" || p === "/llms.txt") {
    return ["sisyphusdev.com", "www.sisyphusdev.com"];
  }
  if (p.startsWith("/posiwid/") || p.startsWith("/design/") || p.startsWith("/goals/")) return ["purpose.sisyphusdev.com"];
  if (p.startsWith("/blog/")) return ["blog.sisyphusdev.com"];
  throw new Error(`build-discovery: no host for ${p}`);
}

function metaDescription(html) {
  const m = html.match(/<meta\s+name="description"\s+content="([^"]*)"/i);
  return m ? m[1] : "";
}

function h1Text(html) {
  const m = html.match(/<h1\b[^>]*>([\s\S]*?)<\/h1>/i);
  if (!m) return "";
  return m[1].replace(/<[^>]+>/g, "").replace(/\s+/g, " ").trim();
}

function titleText(html) {
  const m = html.match(/<title>([^<]*)<\/title>/i);
  return m ? m[1].trim() : "";
}

function jsonScript(obj) {
  return `<script type="application/ld+json">${JSON.stringify(obj).replace(/</g, "\\u003c")}</script>`;
}

function structuredData(kind, html, canonical, rel) {
  const description = metaDescription(html);
  const name = h1Text(html) || titleText(html);
  if (kind === "home") {
    return {
      "@context": "https://schema.org",
      "@graph": [
        { ...ORG, logo: "https://sisyphusdev.com/logo.png" },
        {
          "@type": "WebSite",
          name: "sisyphusdev",
          url: canonical,
          description,
          publisher: ORG,
        },
      ],
    };
  }
  if (kind === "app") {
    return {
      "@context": "https://schema.org",
      "@type": "WebApplication",
      name,
      url: canonical,
      description,
      applicationCategory: "BusinessApplication",
      operatingSystem: "Web",
      browserRequirements: "Requires JavaScript",
      isAccessibleForFree: true,
      offers: { "@type": "Offer", price: "0", priceCurrency: "USD" },
      provider: ORG,
    };
  }
  if (kind === "blog") {
    return {
      "@context": "https://schema.org",
      "@type": "Blog",
      name: "sisyphusdev blog",
      url: canonical,
      description,
      publisher: ORG,
    };
  }
  if (kind === "post") {
    const date = html.match(/<time\s+datetime="(\d{4}-\d{2}-\d{2})"/);
    if (!date) throw new Error(`build-discovery: ${rel} has no publication date`);
    return {
      "@context": "https://schema.org",
      "@type": "BlogPosting",
      headline: name,
      description,
      datePublished: date[1],
      url: canonical,
      inLanguage: "en",
      author: { "@type": "Person", name: "Marc Dugas" },
      publisher: ORG,
      mainEntityOfPage: canonical,
    };
  }
  return {
    "@context": "https://schema.org",
    "@type": "WebPage",
    name,
    url: canonical,
    description,
    isPartOf: { "@type": "WebSite", name: "sisyphusdev", url: "https://sisyphusdev.com/" },
    publisher: ORG,
  };
}

function injectHead(html, { canonical, markdown, data }) {
  if ((html.match(/rel="canonical"/g) || []).length !== 0) {
    throw new Error("build-discovery: a page already has a canonical link");
  }
  const tags = [`<link rel="canonical" href="${canonical}">`];
  if (markdown) tags.push(`<link rel="alternate" type="text/markdown" href="${markdown}">`);
  tags.push(jsonScript(data));
  return html.replace("</head>", `${tags.join("\n")}\n</head>`);
}

export function assertRobots(text) {
  const body = text
    .split(/\r?\n/)
    .map((line) => line.trim())
    .filter((line) => line !== "" && !line.startsWith("#"));
  if (body[0] !== "User-agent: *" || !body.includes("Allow: /")) {
    throw new Error("build-discovery: robots.txt allow policy must stay User-agent: * / Allow: / (MPUB-D-25)");
  }
  if (!body.includes("Content-Signal: search=yes, ai-input=yes, ai-train=yes")) {
    throw new Error("build-discovery: robots.txt is missing Content-Signal: search=yes, ai-input=yes, ai-train=yes");
  }
  if (/^\s*Disallow\s*:/im.test(text)) throw new Error("build-discovery: robots.txt must not disallow a path");
  for (const host of SITEMAP_HOSTS) {
    const line = `Sitemap: https://${host}/sitemap.xml`;
    if (!text.includes(line)) throw new Error(`build-discovery: robots.txt is missing ${line}`);
  }
}

export function fileForPath(p) {
  if (p === "/") return "index.html";
  if (p.endsWith("/")) return `${p.slice(1)}index.html`;
  if (/\.[a-z0-9]+$/i.test(p)) return p.slice(1);
  return `${p.slice(1)}.html`;
}

export function buildDiscovery(distDir) {
  if (!existsSync(join(distDir, "llms.txt"))) throw new Error("build-discovery: llms.txt is missing");
  const byHost = Object.fromEntries(SITEMAP_HOSTS.map((host) => [host, []]));
  const preview = [];
  const add = (p) => {
    preview.push(p);
    for (const host of hostsForPath(p)) byHost[host].push(`https://${host}${p}`);
  };

  for (const rel of htmlFiles(distDir)) {
    const kind = kindOf(rel);
    if (kind === "skip") continue;
    const htmlPath = join(distDir, rel);
    const html = readFileSync(htmlPath, "utf8");
    const canonical = canonicalUrl(rel);
    const mdPath = markdownPath(rel);
    let markdownHref = null;
    if (mdPath) {
      const markdown = htmlToMarkdown(html);
      const heading = h1Text(html);
      if (!heading || !markdown.includes(heading)) {
        throw new Error(`build-discovery: markdown for ${rel} does not contain its heading`);
      }
      const mdFile = rel === "index.html" ? "index.md" : rel === "feedback.html" ? "feedback.md" : rel === "privacy.html" ? "privacy.md" : rel.replace(/index\.html$/, "index.md");
      writeFileSync(join(distDir, mdFile), markdown);
      markdownHref = mdPath;
      add(mdPath);
    }
    const next = injectHead(html, { canonical, markdown: markdownHref, data: structuredData(kind, html, canonical, rel) });
    if ((next.match(/rel="canonical"/g) || []).length !== 1) {
      throw new Error(`build-discovery: ${rel} does not have one canonical link`);
    }
    writeFileSync(htmlPath, next);
    add(publicPath(rel));
  }
  add("/llms.txt");

  const dir = join(distDir, "sitemaps");
  mkdirSync(dir, { recursive: true });
  for (const host of SITEMAP_HOSTS) {
    const urls = [...new Set(byHost[host])].sort();
    if (!urls.length) throw new Error(`build-discovery: ${host} sitemap is empty`);
    writeFileSync(join(dir, `${host}.xml`), sitemapXml(urls));
  }
  const paths = [...new Set(preview)].sort();
  writeFileSync(join(dir, "preview-paths.txt"), paths.join("\n") + "\n");
  for (const p of paths) {
    const file = join(distDir, fileForPath(p));
    if (!existsSync(file)) throw new Error(`build-discovery: ${p} has no file at ${fileForPath(p)}`);
  }
  assertRobots(readFileSync(join(distDir, "robots.txt"), "utf8"));
  return { paths, byHost };
}

if (process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1]) {
  const distDir = process.argv[2] || "dist";
  try {
    const { paths } = buildDiscovery(distDir);
    console.log(`build-discovery: ${paths.length} public path(s), ${SITEMAP_HOSTS.length} sitemaps`);
  } catch (e) {
    console.error(e.message);
    process.exit(1);
  }
}
