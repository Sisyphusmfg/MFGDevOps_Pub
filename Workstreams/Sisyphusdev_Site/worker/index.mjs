// Worker for sisyphusdev.com and its app subdomains (SDEV-D-09).
// Static files come from dist/ through the ASSETS binding. This script sends
// app paths to the subdomain that owns them and opens the app at its first tool.
// The privacy notice is dist/privacy.html. Assets HTML handling serves that file
// at /privacy with status 200. The accessibility statement is
// dist/accessibility.html, served at /accessibility the same way.
// The feedback form is dist/feedback.html, served at /feedback. The Worker
// injects TURNSTILE_SITE_KEY into that HTML and handles POST /feedback.
// Do not rewrite /privacy, /accessibility or /feedback to /<name>/index.html:
// that path is redirected back to the extensionless path, which loops.
// /sitemap.xml is chosen per host. /llms.txt and *.md keep a text content type (MPUB-D-30).
// Owner domain: Workstreams/Sisyphusdev_Site/ (see its INDEX.md).

import { handleFeedbackPost, isFeedbackPath, serveFeedbackPage } from "./feedback.mjs";

// Subdomain -> the app paths it serves and the path "/" opens.
export const APPS = {
  "purpose.sisyphusdev.com": {
    name: "System Design and Analysis",
    paths: ["/posiwid/", "/design/", "/goals/"],
    home: "/posiwid/",
  },
  "blog.sisyphusdev.com": {
    name: "Blog",
    paths: ["/blog/"],
    home: "/blog/",
  },
};

// Hosts that serve the home page and app directory.
export const SITE_HOSTS = ["sisyphusdev.com", "www.sisyphusdev.com"];

function appForPath(pathname) {
  for (const [host, app] of Object.entries(APPS)) {
    for (const p of app.paths) {
      if (pathname === p.slice(0, -1) || pathname.startsWith(p)) return host;
    }
  }
  return null;
}

export function route(url) {
  const host = url.hostname;
  const app = APPS[host];
  if (app && url.pathname === "/") {
    return { redirect: `https://${host}${app.home}${url.search}`, status: 302 };
  }
  if (SITE_HOSTS.includes(host)) {
    const target = appForPath(url.pathname);
    if (target) {
      return { redirect: `https://${target}${url.pathname}${url.search}${url.hash}`, status: 301 };
    }
  }
  // Every other host (workers.dev previews included) and path serves files as-is.
  // /privacy, /accessibility and /feedback are three of those paths. GET must reach the form.
  return null;
}

// Scheduled blog posts (BLOG-D-05, SDEV-D-13). The site is static, so a post
// dated in the future only appears when the site is rebuilt on or after its
// date. Once a week (Monday, 11:15 UTC) the cron trigger in wrangler.jsonc
// reads the deployed blog/schedule.json; when its next date has arrived, it
// POSTs the Workers Builds deploy hook, which rebuilds main and publishes
// the post. A dated post can go live up to six days after its date.
// The hook URL is the Worker secret BLOG_DEPLOY_HOOK, never a file.
export function todayInNewYork(now = new Date()) {
  return new Intl.DateTimeFormat("en-CA", { timeZone: "America/New_York", year: "numeric", month: "2-digit", day: "2-digit" }).format(now);
}

export function rebuildDue(schedule, today) {
  return Boolean(schedule && typeof schedule.next === "string" && schedule.next <= today);
}

export async function checkSchedule(env, now = new Date()) {
  const today = todayInNewYork(now);
  const res = await env.ASSETS.fetch(new Request("https://blog.sisyphusdev.com/blog/schedule.json"));
  if (!res.ok) {
    console.error(`blog schedule: blog/schedule.json returned ${res.status}; no rebuild`);
    return { today, rebuilt: false, reason: `schedule.json ${res.status}` };
  }
  const schedule = await res.json();
  if (!rebuildDue(schedule, today)) {
    console.log(`blog schedule: next ${schedule.next ?? "none"}, today ${today}; no rebuild`);
    return { today, rebuilt: false, reason: "not due" };
  }
  if (!env.BLOG_DEPLOY_HOOK) {
    console.error(`blog schedule: a post dated ${schedule.next} is due but the BLOG_DEPLOY_HOOK secret is not set`);
    return { today, rebuilt: false, reason: "no hook" };
  }
  const hook = await fetch(env.BLOG_DEPLOY_HOOK, { method: "POST" });
  if (!hook.ok) {
    console.error(`blog schedule: deploy hook returned ${hook.status}`);
    return { today, rebuilt: false, reason: `hook ${hook.status}` };
  }
  console.log(`blog schedule: post dated ${schedule.next} is due; rebuild started`);
  return { today, rebuilt: true, reason: "due" };
}

// One prebuilt sitemap per production host (MPUB-D-30). Preview hosts are not
// known at build time, so the Worker fills preview-paths.txt with that host.
export const SITEMAP_FILES = {
  "sisyphusdev.com": "/sitemaps/sisyphusdev.com.xml",
  "www.sisyphusdev.com": "/sitemaps/www.sisyphusdev.com.xml",
  "purpose.sisyphusdev.com": "/sitemaps/purpose.sisyphusdev.com.xml",
  "blog.sisyphusdev.com": "/sitemaps/blog.sisyphusdev.com.xml",
};

const PREVIEW_SITEMAP_PATHS = "/sitemaps/preview-paths.txt";

export function escapeXml(s) {
  return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
}

export function sitemapXml(locs) {
  const rows = locs.map((loc) => `  <url><loc>${escapeXml(loc)}</loc></url>`).join("\n");
  return `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${rows}\n</urlset>\n`;
}

export function assetContentType(pathname) {
  if (pathname === "/llms.txt") return "text/plain; charset=utf-8";
  if (pathname.endsWith(".md")) return "text/markdown; charset=utf-8";
  return null;
}

function withType(res, type) {
  const headers = new Headers(res.headers);
  if (type && res.status === 200) headers.set("content-type", type);
  return new Response(res.body, { status: res.status, headers });
}

export async function serveSitemap(env, url) {
  const file = SITEMAP_FILES[url.hostname];
  if (file) {
    const res = await env.ASSETS.fetch(new Request(new URL(file, url.origin)));
    return withType(res, "application/xml; charset=utf-8");
  }
  const list = await env.ASSETS.fetch(new Request(new URL(PREVIEW_SITEMAP_PATHS, url.origin)));
  if (!list.ok) {
    return new Response("sitemap unavailable\n", { status: 404, headers: { "content-type": "text/plain; charset=utf-8" } });
  }
  const paths = (await list.text()).split(/\r?\n/).map((line) => line.trim()).filter(Boolean);
  const origin = url.origin.replace(/\/$/, "");
  return new Response(sitemapXml(paths.map((p) => origin + p)), {
    status: 200,
    headers: { "content-type": "application/xml; charset=utf-8" },
  });
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const r = route(url);
    if (r) return Response.redirect(r.redirect, r.status);
    if (url.pathname === "/sitemap.xml") return serveSitemap(env, url);
    if (isFeedbackPath(url.pathname) && request.method === "POST") {
      return handleFeedbackPost(request, env);
    }
    if (isFeedbackPath(url.pathname) && (request.method === "GET" || request.method === "HEAD")) {
      return serveFeedbackPage(request, env);
    }
    const res = await env.ASSETS.fetch(request);
    const type = assetContentType(url.pathname);
    return type ? withType(res, type) : res;
  },
  async scheduled(event, env, ctx) {
    ctx.waitUntil(checkSchedule(env, new Date(event.scheduledTime)));
  },
};
