// Visitor feedback for sisyphusdev.com. GET /feedback is the form.
// POST /feedback validates the body, checks Turnstile, and emails the owner.
// Secrets stay in Worker env: TURNSTILE_SITE_KEY, TURNSTILE_SECRET, FEEDBACK_BOT_EMAIL.

export const FEEDBACK_MAX_BYTES = 16 * 1024;
export const FEEDBACK_RATE_LIMIT = 5;
export const FEEDBACK_RATE_WINDOW_SEC = 10 * 60;
export const DEFAULT_TURNSTILE_HOSTNAMES =
  "sisyphusdev.com,www.sisyphusdev.com,purpose.sisyphusdev.com,blog.sisyphusdev.com";
export const DEFAULT_FEEDBACK_TO = "Marc.Dugas@sisyphusmfg.com";
export const FEEDBACK_FROM = "feedback@sisyphusdev.com";
export const FEEDBACK_TOPICS = ["Homepage", "Purpose tools", "Blog", "Accessibility", "Other"];

const SITEVERIFY = "https://challenges.cloudflare.com/turnstile/v0/siteverify";
const TURNSTILE_SCRIPT = "https://challenges.cloudflare.com/turnstile/v0/api.js";

export function escapeHtml(s) {
  return String(s)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

export function stripHeaderValue(s) {
  return String(s ?? "").replace(/[\r\n]+/g, " ").trim();
}

export function allowedHostnames(env) {
  const raw = (env && env.TURNSTILE_HOSTNAMES) || DEFAULT_TURNSTILE_HOSTNAMES;
  return new Set(
    String(raw)
      .split(",")
      .map((h) => h.trim().toLowerCase())
      .filter((h) => h && h !== "localhost" && h !== "127.0.0.1"),
  );
}

export function wantsJson(request) {
  const accept = request.headers.get("accept") || "";
  return accept.toLowerCase().includes("application/json");
}

function jsonResponse(status, body) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "content-type": "application/json; charset=utf-8" },
  });
}

function htmlPage(status, title, message) {
  const html = `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${escapeHtml(title)} — sisyphusdev</title>
</head>
<body>
<main>
  <h1>${escapeHtml(title)}</h1>
  <p role="status">${escapeHtml(message)}</p>
  <p><a href="/feedback">Back to the feedback form</a></p>
</main>
</body>
</html>
`;
  return new Response(html, {
    status,
    headers: { "content-type": "text/html; charset=utf-8" },
  });
}

export function reply(request, status, { ok, message, error }) {
  if (wantsJson(request)) {
    return jsonResponse(status, ok ? { ok: true, message } : { ok: false, error: error || message });
  }
  return htmlPage(status, ok ? "Feedback sent" : "Feedback not sent", ok ? message : error || message);
}

export function injectTurnstile(html, siteKey) {
  const notice = siteKey
    ? ""
    : `<p class="notice" id="turnstile-config">This form is awaiting final configuration. You can still read this page. Sending stays off until the site owner finishes setup.</p>`;
  const widget = siteKey
    ? `<script src="${TURNSTILE_SCRIPT}" async defer></script>
    <div class="cf-turnstile" data-sitekey="${escapeHtml(siteKey)}" data-action="feedback"></div>`
    : "";
  return html.replace("<!--TURNSTILE_NOTICE-->", notice).replace("<!--TURNSTILE_WIDGET-->", widget);
}

export async function serveFeedbackPage(request, env) {
  const assetUrl = new URL(request.url);
  assetUrl.pathname = "/feedback";
  const res = await env.ASSETS.fetch(new Request(assetUrl, request));
  if (!res.ok) return res;
  const html = injectTurnstile(await res.text(), env.TURNSTILE_SITE_KEY || "");
  const headers = new Headers(res.headers);
  headers.set("content-type", "text/html; charset=utf-8");
  headers.delete("set-cookie");
  headers.delete("content-length");
  return new Response(html, { status: 200, headers });
}

async function readLimitedBody(request) {
  const declared = Number(request.headers.get("content-length") || "0");
  if (Number.isFinite(declared) && declared > FEEDBACK_MAX_BYTES) {
    return { tooLarge: true };
  }
  const buf = await request.arrayBuffer();
  if (buf.byteLength > FEEDBACK_MAX_BYTES) return { tooLarge: true };
  return { text: new TextDecoder().decode(buf) };
}

export function parseFields(contentType, text) {
  const type = (contentType || "").split(";")[0].trim().toLowerCase();
  if (type === "application/json") {
    const data = JSON.parse(text || "{}");
    if (!data || typeof data !== "object" || Array.isArray(data)) throw new Error("invalid json");
    return {
      topic: data.topic,
      message: data.message,
      replyTo: data.replyTo ?? data.reply_to ?? "",
      token: data["cf-turnstile-response"] ?? data.turnstile ?? "",
    };
  }
  if (type === "application/x-www-form-urlencoded" || type === "") {
    const params = new URLSearchParams(text);
    return {
      topic: params.get("topic"),
      message: params.get("message"),
      replyTo: params.get("replyTo") || params.get("reply_to") || "",
      token: params.get("cf-turnstile-response") || "",
    };
  }
  return null;
}

function looksLikeEmail(value) {
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value) && value.length <= 254;
}

export function validateFields(fields) {
  const topic = stripHeaderValue(fields.topic);
  const replyTo = stripHeaderValue(fields.replyTo);
  const message = String(fields.message ?? "").replace(/\r\n/g, "\n").replace(/\r/g, "\n");
  const token = String(fields.token ?? "").trim();
  if (!FEEDBACK_TOPICS.includes(topic)) return { error: "Choose a page or topic from the list." };
  if (message.trim().length < 10 || message.length > 4000) {
    return { error: "The message must be 10 to 4000 characters." };
  }
  if (replyTo && !looksLikeEmail(replyTo)) return { error: "The reply-to email is not valid." };
  return { topic, message, replyTo, token };
}

const fallbackStore = new Map();
const fallbackCache = {
  async match(req) {
    const hit = fallbackStore.get(req.url);
    return hit ? new Response(hit) : undefined;
  },
  async put(req, res) {
    fallbackStore.set(req.url, await res.text());
  },
};

function rateCache() {
  try {
    if (typeof caches !== "undefined" && caches.default) return caches.default;
  } catch {
    // Node tests have no Cache API.
  }
  return fallbackCache;
}

export async function checkRateLimit(ip, cache = rateCache()) {
  const key = new Request(`https://sisyphusdev.com/__feedback-rate/${encodeURIComponent(ip || "unknown")}`);
  const hit = await cache.match(key);
  const count = hit ? Number(await hit.text()) || 0 : 0;
  if (count >= FEEDBACK_RATE_LIMIT) return false;
  await cache.put(
    key,
    new Response(String(count + 1), { headers: { "Cache-Control": `max-age=${FEEDBACK_RATE_WINDOW_SEC}` } }),
  );
  return true;
}

export async function verifyTurnstile(env, token, ip) {
  const secret = env.TURNSTILE_SECRET;
  const hosts = allowedHostnames(env);
  if (!secret || typeof token !== "string" || token.length === 0 || token.length > 2048 || hosts.size === 0) {
    return false;
  }
  let result;
  try {
    const r = await fetch(SITEVERIFY, {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      signal: AbortSignal.timeout(10_000),
      body: new URLSearchParams({
        secret,
        response: token,
        remoteip: ip || "",
      }),
    });
    if (!r.ok) return false;
    result = await r.json();
  } catch {
    return false;
  }
  return result && result.success === true && result.action === "feedback" && hosts.has(String(result.hostname || "").toLowerCase());
}

function mailBodies({ topic, message, replyTo, host }) {
  const replyLine = replyTo ? `Reply-to: ${replyTo}` : "Reply-to: (none given)";
  const text = `Feedback from sisyphusdev.com

Topic: ${topic}
Host: ${host}
${replyLine}

${message}
`;
  const html = `<p>Feedback from sisyphusdev.com</p>
<p>Topic: ${escapeHtml(topic)}<br>Host: ${escapeHtml(host)}<br>${escapeHtml(replyLine)}</p>
<pre>${escapeHtml(message)}</pre>`;
  return { text, html };
}

export async function sendFeedbackEmail(env, fields, host) {
  if (!env.FEEDBACK_EMAIL || typeof env.FEEDBACK_EMAIL.send !== "function") {
    throw new Error("FEEDBACK_EMAIL binding is not available");
  }
  const to = env.FEEDBACK_TO_EMAIL || DEFAULT_FEEDBACK_TO;
  const { text, html } = mailBodies({ ...fields, host });
  const base = {
    from: { email: FEEDBACK_FROM, name: "sisyphusdev feedback" },
    subject: `Site feedback: ${fields.topic}`,
    text,
    html,
  };
  if (fields.replyTo) base.replyTo = fields.replyTo;
  await env.FEEDBACK_EMAIL.send({ ...base, to });
  const bot = stripHeaderValue(env.FEEDBACK_BOT_EMAIL || "");
  if (bot) await env.FEEDBACK_EMAIL.send({ ...base, to: bot });
}

export async function handleFeedbackPost(request, env) {
  const ip = request.headers.get("CF-Connecting-IP") || "";
  const limited = await readLimitedBody(request);
  if (limited.tooLarge) {
    return reply(request, 413, { ok: false, error: "The submission is too large." });
  }
  if (!(await checkRateLimit(ip))) {
    return reply(request, 429, { ok: false, error: "Too many submissions. Try again later." });
  }
  let fields;
  try {
    fields = parseFields(request.headers.get("content-type"), limited.text);
  } catch {
    return reply(request, 400, { ok: false, error: "The submission could not be read." });
  }
  if (!fields) {
    return reply(request, 415, { ok: false, error: "Send the form as application/x-www-form-urlencoded or application/json." });
  }
  const checked = validateFields(fields);
  if (checked.error) return reply(request, 400, { ok: false, error: checked.error });
  const turnstileOk = await verifyTurnstile(env, checked.token, ip);
  if (!turnstileOk) return reply(request, 403, { ok: false, error: "The security check failed." });
  try {
    await sendFeedbackEmail(env, checked, new URL(request.url).hostname);
  } catch (err) {
    console.error("feedback email failed", err && err.code, err && err.message);
    return reply(request, 502, { ok: false, error: "The feedback could not be delivered." });
  }
  return reply(request, 200, { ok: true, message: "Thank you. Your feedback was sent." });
}

export function isFeedbackPath(pathname) {
  return pathname === "/feedback" || pathname === "/feedback/";
}
