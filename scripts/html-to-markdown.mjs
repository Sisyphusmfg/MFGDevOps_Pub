// Turn a built HTML page into Markdown of its visible text.
// No dependencies. Script and style are dropped before parsing, so a "<"
// inside a script cannot break the walk. Hidden elements are skipped.

const VOID = new Set(["area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"]);
const RAW = new Set(["script", "style"]);

export function decodeEntities(s) {
  return String(s)
    .replace(/&nbsp;/gi, " ")
    .replace(/&amp;/gi, "&")
    .replace(/&lt;/gi, "<")
    .replace(/&gt;/gi, ">")
    .replace(/&quot;/gi, '"')
    .replace(/&#39;|&apos;/gi, "'")
    .replace(/&#(\d+);/g, (_, n) => String.fromCodePoint(Number(n)))
    .replace(/&#x([0-9a-f]+);/gi, (_, n) => String.fromCodePoint(parseInt(n, 16)));
}

function parseAttrs(s) {
  const attrs = {};
  const re = /([^\s=/]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"']+)))?/g;
  let m;
  while ((m = re.exec(s))) attrs[m[1].toLowerCase()] = decodeEntities(m[2] ?? m[3] ?? m[4] ?? "");
  return attrs;
}

function tokenize(html) {
  const tokens = [];
  let i = 0;
  while (i < html.length) {
    if (html.startsWith("<!--", i)) {
      const end = html.indexOf("-->", i);
      i = end === -1 ? html.length : end + 3;
      continue;
    }
    if (html[i] !== "<") {
      const next = html.indexOf("<", i);
      const text = html.slice(i, next === -1 ? html.length : next);
      i = next === -1 ? html.length : next;
      if (text) tokens.push({ type: "text", text: decodeEntities(text) });
      continue;
    }
    const end = html.indexOf(">", i);
    if (end === -1) break;
    let raw = html.slice(i + 1, end).trim();
    i = end + 1;
    if (!raw || raw.startsWith("!") || raw.startsWith("?")) continue;
    if (raw.startsWith("/")) {
      tokens.push({ type: "end", tag: raw.slice(1).trim().split(/\s/)[0].toLowerCase() });
      continue;
    }
    const selfClose = raw.endsWith("/");
    if (selfClose) raw = raw.slice(0, -1).trim();
    const m = raw.match(/^([a-zA-Z0-9]+)\s*([\s\S]*)$/);
    if (!m) continue;
    const tag = m[1].toLowerCase();
    const attrs = parseAttrs(m[2] || "");
    if (RAW.has(tag)) {
      const close = html.slice(i).match(new RegExp(`</${tag}\\s*>`, "i"));
      i = close ? i + close.index + close[0].length : html.length;
      continue;
    }
    if (selfClose || VOID.has(tag)) tokens.push({ type: "void", tag, attrs });
    else tokens.push({ type: "start", tag, attrs });
  }
  return tokens;
}

function joinInline(chunks) {
  let s = "";
  for (const c of chunks) {
    if (!c || !c.text) continue;
    if (s && !/\s$/.test(s) && !/^[\s,.;:!?)]/.test(c.text)) s += " ";
    s += c.text;
  }
  return s.replace(/[ \t]+/g, " ").replace(/ *\n */g, "\n").trim();
}

function readUntil(tokens, state, endTag) {
  const chunks = [];
  while (state.i < tokens.length) {
    const t = tokens[state.i++];
    if (t.type === "end") {
      if (t.tag === endTag) break;
      continue;
    }
    if (t.type === "text") {
      chunks.push({ block: false, text: t.text });
      continue;
    }
    if (t.type === "void") {
      chunks.push(formatVoid(t));
      continue;
    }
    if (Object.hasOwn(t.attrs, "hidden")) {
      skipTag(tokens, state, t.tag);
      continue;
    }
    const wasPre = state.pre;
    if (t.tag === "pre") state.pre = true;
    const children = readUntil(tokens, state, t.tag);
    state.pre = wasPre;
    chunks.push(formatStart(t, children, t.tag === "pre" ? true : wasPre));
  }
  return chunks;
}

function skipTag(tokens, state, tag) {
  let depth = 1;
  while (state.i < tokens.length && depth > 0) {
    const t = tokens[state.i++];
    if (t.type === "start" && t.tag === tag) depth++;
    else if (t.type === "end" && t.tag === tag) depth--;
  }
}

function formatVoid(t) {
  if ((t.tag === "input" || t.tag === "textarea") && t.attrs.placeholder) {
    return { block: true, text: `Example: ${t.attrs.placeholder}` };
  }
  if (t.tag === "img" && t.attrs.alt) return { block: false, text: t.attrs.alt };
  if (t.tag === "br") return { block: false, text: "\n" };
  if (t.tag === "hr") return { block: true, text: "---" };
  return { block: false, text: "" };
}

function formatStart(t, children, inPre) {
  const tag = t.tag;
  if (/^h[1-6]$/.test(tag)) {
    return { block: true, text: `${"#".repeat(Number(tag[1]))} ${joinInline(children)}` };
  }
  if (tag === "a") {
    const text = joinInline(children);
    const href = t.attrs.href || "";
    if (!text) return { block: false, text: "" };
    if (!href || /^javascript:/i.test(href)) return { block: false, text: text };
    return { block: false, text: `[${text}](${href})` };
  }
  if (tag === "strong" || tag === "b") {
    const text = joinInline(children);
    return { block: false, text: text ? `**${text}**` : "" };
  }
  if (tag === "em" || tag === "i" || tag === "cite") {
    const text = joinInline(children);
    return { block: false, text: text ? `*${text}*` : "" };
  }
  if (tag === "code") {
    const text = children.map((c) => c.text || "").join("");
    if (inPre) return { block: false, text };
    return { block: false, text: text.trim() ? `\`${text.trim()}\`` : "" };
  }
  if (tag === "pre") {
    const text = children.map((c) => c.text || "").join("").replace(/\n$/, "").trim();
    if (!text) return { block: false, text: "" };
    return { block: true, text: "```\n" + text + "\n```" };
  }
  if (tag === "blockquote") {
    const text = joinInline(children);
    if (!text) return { block: false, text: "" };
    return { block: true, text: text.split("\n").map((line) => `> ${line}`).join("\n") };
  }
  if (tag === "ul" || tag === "ol") {
    const items = [];
    for (const c of children) {
      const text = (c.text || "").trim();
      if (!text) continue;
      items.push(text);
    }
    if (!items.length) return { block: false, text: "" };
    const lines = items.map((text, n) => (tag === "ol" ? `${n + 1}. ${text.replace(/^- /, "")}` : `- ${text.replace(/^- /, "")}`));
    return { block: true, text: lines.join("\n") };
  }
  if (tag === "li") {
    const text = joinInline(children);
    return { block: true, text };
  }
  if (tag === "select") {
    const opts = children.map((c) => (c.text || "").trim()).filter(Boolean);
    if (!opts.length) return { block: false, text: "" };
    return { block: true, text: `Options: ${opts.join("; ")}` };
  }
  if (tag === "option") return { block: false, text: joinInline(children) };
  if (tag === "p" || tag === "legend" || tag === "label" || tag === "button" || tag === "figcaption" || tag === "time") {
    const text = joinInline(children);
    return text ? { block: true, text } : { block: false, text: "" };
  }
  // Containers: keep child blocks, and keep a paragraph when the children are inline.
  const blocks = children.filter((c) => c && c.text && c.text.trim());
  if (!blocks.length) return { block: false, text: "" };
  if (blocks.every((c) => !c.block)) {
    const text = joinInline(blocks);
    return text ? { block: true, text } : { block: false, text: "" };
  }
  return { block: true, text: blocks.map((c) => c.text.trim()).filter(Boolean).join("\n\n") };
}

function stringify(chunks) {
  const parts = [];
  for (const c of chunks) {
    if (!c || !c.text || !c.text.trim()) continue;
    parts.push(c.text.trim());
  }
  return parts.join("\n\n").replace(/[ \t]+\n/g, "\n").replace(/\n{3,}/g, "\n\n").trim() + "\n";
}

export function htmlToMarkdown(html) {
  const bodyMatch = String(html).match(/<body[^>]*>([\s\S]*)<\/body>/i);
  const body = bodyMatch ? bodyMatch[1] : String(html);
  const tokens = tokenize(body);
  const chunks = readUntil(tokens, { i: 0, pre: false }, null);
  const out = stringify(chunks);
  return out === "\n" ? "" : out;
}
