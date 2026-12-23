// Run: node --test Workstreams/Sisyphusdev_Site/worker/test/feedback.test.mjs
import { test } from "node:test";
import assert from "node:assert/strict";
import worker from "../index.mjs";
import {
  allowedHostnames,
  checkRateLimit,
  injectTurnstile,
  parseFields,
  stripHeaderValue,
  validateFields,
} from "../feedback.mjs";

function memoryCache() {
  const store = new Map();
  return {
    async match(req) {
      const hit = store.get(req.url);
      return hit ? new Response(hit) : undefined;
    },
    async put(req, res) {
      store.set(req.url, await res.text());
    },
  };
}

test("header-bound fields lose CR and LF", () => {
  assert.equal(stripHeaderValue("Blog\r\nBcc: x"), "Blog Bcc: x");
});

test("Turnstile host list drops localhost", () => {
  const hosts = allowedHostnames({ TURNSTILE_HOSTNAMES: "sisyphusdev.com,localhost,127.0.0.1" });
  assert.equal(hosts.has("sisyphusdev.com"), true);
  assert.equal(hosts.has("localhost"), false);
  assert.equal(hosts.has("127.0.0.1"), false);
});

test("injectTurnstile writes the site key or a configuration notice", () => {
  const src = "<!--TURNSTILE_NOTICE--><!--TURNSTILE_WIDGET-->";
  assert.match(injectTurnstile(src, ""), /awaiting final configuration/);
  assert.doesNotMatch(injectTurnstile(src, ""), /cf-turnstile/);
  const withKey = injectTurnstile(src, "site-key-public");
  assert.match(withKey, /data-sitekey="site-key-public"/);
  assert.match(withKey, /data-action="feedback"/);
  assert.match(withKey, /challenges.cloudflare.com\/turnstile\/v0\/api.js/);
});

test("urlencoded and JSON bodies parse", () => {
  const form = parseFields("application/x-www-form-urlencoded", "topic=Blog&message=Hello+there+friend&replyTo=");
  assert.equal(form.topic, "Blog");
  const json = parseFields("application/json", JSON.stringify({ topic: "Other", message: "A long enough note", replyTo: "a@b.co" }));
  assert.equal(json.replyTo, "a@b.co");
});

test("message length is enforced", () => {
  assert.equal(validateFields({ topic: "Blog", message: "short", replyTo: "", token: "t" }).error != null, true);
  assert.equal(validateFields({ topic: "Blog", message: "long enough message", replyTo: "", token: "t" }).topic, "Blog");
});

test("rate limit allows five posts then blocks", async () => {
  const cache = memoryCache();
  for (let i = 0; i < 5; i++) assert.equal(await checkRateLimit("203.0.113.9", cache), true);
  assert.equal(await checkRateLimit("203.0.113.9", cache), false);
});

function assetEnv(html, extra = {}) {
  return {
    ASSETS: {
      fetch: async () => new Response(html, { status: 200, headers: { "content-type": "text/html" } }),
    },
    ...extra,
  };
}

const FORM = `<!doctype html><html><body>
<h1>Feedback</h1>
<form method="post" action="/feedback">
<label for="message">Message</label>
<textarea id="message" name="message"></textarea>
<!--TURNSTILE_NOTICE-->
<!--TURNSTILE_WIDGET-->
</form>
<p>See the <a href="/privacy">privacy notice</a>.</p>
</body></html>`;

test("GET /feedback is 200 without JavaScript content and without a site key", async () => {
  const res = await worker.fetch(new Request("https://sisyphusdev.com/feedback"), assetEnv(FORM));
  assert.equal(res.status, 200);
  assert.equal(res.headers.get("set-cookie"), null);
  const html = await res.text();
  assert.match(html, /<h1>Feedback<\/h1>/);
  assert.match(html, /awaiting final configuration/);
  assert.match(html, /privacy notice/);
});

test("GET /feedback injects the Turnstile site key", async () => {
  const res = await worker.fetch(
    new Request("https://purpose.sisyphusdev.com/feedback"),
    assetEnv(FORM, { TURNSTILE_SITE_KEY: "public-site-key" }),
  );
  const html = await res.text();
  assert.match(html, /data-sitekey="public-site-key"/);
  assert.doesNotMatch(html, /awaiting final configuration/);
});

test("POST /feedback rejects an oversized body", async () => {
  const res = await worker.fetch(
    new Request("https://sisyphusdev.com/feedback", {
      method: "POST",
      headers: { "content-type": "application/x-www-form-urlencoded", "content-length": "20000", Accept: "application/json" },
      body: "topic=Blog&message=0123456789",
    }),
    assetEnv(FORM),
  );
  assert.equal(res.status, 413);
});

test("POST /feedback fails closed when Turnstile does not succeed", async () => {
  const realFetch = globalThis.fetch;
  globalThis.fetch = async () => new Response(JSON.stringify({ success: false }), { status: 200 });
  try {
    const res = await worker.fetch(
      new Request("https://sisyphusdev.com/feedback", {
        method: "POST",
        headers: {
          "content-type": "application/json",
          Accept: "application/json",
          "CF-Connecting-IP": "203.0.113.10",
        },
        body: JSON.stringify({
          topic: "Blog",
          message: "This is a long enough message.",
          "cf-turnstile-response": "token",
        }),
      }),
      assetEnv(FORM, { TURNSTILE_SECRET: "secret" }),
    );
    assert.equal(res.status, 403);
    assert.equal(res.headers.get("set-cookie"), null);
  } finally {
    globalThis.fetch = realFetch;
  }
});

test("POST /feedback emails the owner and optional bot inbox", async () => {
  const sent = [];
  const realFetch = globalThis.fetch;
  globalThis.fetch = async () =>
    new Response(JSON.stringify({ success: true, action: "feedback", hostname: "sisyphusdev.com" }), { status: 200 });
  try {
    const res = await worker.fetch(
      new Request("https://sisyphusdev.com/feedback", {
        method: "POST",
        headers: {
          "content-type": "application/x-www-form-urlencoded",
          Accept: "application/json",
          "CF-Connecting-IP": "203.0.113.11",
        },
        body: "topic=Homepage&message=The+home+page+count+looks+wrong.&replyTo=visitor%40example.com&cf-turnstile-response=token",
      }),
      assetEnv(FORM, {
        TURNSTILE_SECRET: "secret",
        FEEDBACK_TO_EMAIL: "Marc.Dugas@sisyphusmfg.com",
        FEEDBACK_BOT_EMAIL: "maintenance@example.com",
        FEEDBACK_EMAIL: {
          send: async (msg) => {
            sent.push(msg);
            return { messageId: "id" };
          },
        },
      }),
    );
    assert.equal(res.status, 200);
    const body = await res.json();
    assert.equal(body.ok, true);
    assert.equal(sent.length, 2);
    assert.equal(sent[0].to, "Marc.Dugas@sisyphusmfg.com");
    assert.equal(sent[1].to, "maintenance@example.com");
    assert.equal(sent[0].replyTo, "visitor@example.com");
    assert.equal(sent.some((m) => m.to === "visitor@example.com"), false);
  } finally {
    globalThis.fetch = realFetch;
  }
});

test("no-JS POST returns HTML", async () => {
  const realFetch = globalThis.fetch;
  globalThis.fetch = async () =>
    new Response(JSON.stringify({ success: true, action: "feedback", hostname: "www.sisyphusdev.com" }), { status: 200 });
  try {
    const res = await worker.fetch(
      new Request("https://www.sisyphusdev.com/feedback", {
        method: "POST",
        headers: {
          "content-type": "application/x-www-form-urlencoded",
          "CF-Connecting-IP": "203.0.113.12",
        },
        body: "topic=Other&message=Please+look+at+this+page.&cf-turnstile-response=token",
      }),
      assetEnv(FORM, {
        TURNSTILE_SECRET: "secret",
        FEEDBACK_EMAIL: { send: async () => ({ messageId: "id" }) },
      }),
    );
    assert.equal(res.status, 200);
    assert.match(res.headers.get("content-type"), /text\/html/);
    assert.match(await res.text(), /Feedback sent/);
  } finally {
    globalThis.fetch = realFetch;
  }
});
