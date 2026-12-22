// Run: node facharbeit/gui/tests/test_md.mjs  (plain Node, no dependencies)
import assert from "node:assert/strict";
import { renderMarkdown as md } from "../fisi_gui/static/md.js";

let failed = 0;
const test = (name, fn) => {
  try { fn(); console.log("ok  ", name); } catch (e) { failed++; console.log("FAIL", name, "\n    ", e.message.split("\n")[0]); }
};
const time = (s) => { const t = performance.now(); md(s); return performance.now() - t; };

test("runtime: pathological inputs stay fast", () => {
  const n = 200000;
  const cases = ["[".repeat(n), "[a".repeat(n / 2), "[[".repeat(n / 2), "[[OFFEN:".repeat(n / 8),
    "[x](http://".repeat(n / 11), "`".repeat(n), "`x".repeat(n / 2), "**".repeat(n / 2), " *a".repeat(n / 3),
    "| a |\n|---|\n" + "|".repeat(n), "-".repeat(n), "[[a]".repeat(n / 4)];
  for (const c of cases) { const ms = time(c); assert.ok(ms < 1000, `${c.slice(0, 12)}... took ${Math.round(ms)}ms`); }
});

test("code spans stay literal", () => {
  assert.equal(md("`**x** [a](https://e.com) *y*`"), "<p><code>**x** [a](https://e.com) *y*</code></p>");
  assert.equal(md("`<b>`"), "<p><code>&lt;b&gt;</code></p>");
});

test("emphasis may span code spans, slots cannot be forged", () => {
  assert.equal(md("**a `b` c**"), "<p><strong>a <code>b</code> c</strong></p>");
  assert.equal(md("x \u00000\u0000 `<i>`"), "<p>x 0 <code>&lt;i&gt;</code></p>");
});

test("escaping", () => {
  const out = md('<script>alert(1)</script> <img src=x onerror=alert(1)> "q" \'s\'');
  assert.ok(!/<script|<img/.test(out));
  assert.ok(out.includes("&lt;script&gt;") && out.includes("&quot;q&quot;"));
});

test("only http(s) links", () => {
  assert.ok(!md("[x](javascript:alert(1))").includes("<a "));
  assert.ok(!md("[x](data:text/html,hi)").includes("<a "));
  assert.ok(md("[x](https://e.com/a?b=1&c=2)").includes('href="https://e.com/a?b=1&amp;c=2"'));
});

test("quotes in URLs cannot leave the attribute", () => {
  const out = md('[x](https://e.com/"onmouseover="alert(1))');
  const attrs = [...out.match(/<a ([^>]*)>/)[1].matchAll(/([\w-]+)="/g)].map(m => m[1]);
  assert.deepEqual(attrs, ["href", "title", "target", "rel"], out);
  assert.ok(out.includes("&quot;"));
  assert.equal((out.match(/<a /g) || []).length, 1);
});

test("link title shows the escaped target", () => {
  const out = md("[Text](https://example.org/p?a=1&b=2)");
  assert.ok(out.includes('title="https://example.org/p?a=1&amp;b=2"'));
  assert.ok(out.includes('rel="noopener noreferrer"') && out.includes('target="_blank"'));
});

test("link targets are not formatted", () => {
  const out = md("[a](https://e.com/**b**/*c*)");
  assert.ok(!out.includes("<strong>") && !out.includes("<em>"), out);
});

test("brackets in link text", () => {
  assert.ok(md("[siehe [1]](https://e.com)").includes('href="https://e.com"'));
});

test("bracketed TODO markers use the same highlighting as OFFEN", () => {
  assert.equal(md("[TODO Preis <offen>]"), '<p><mark class="marker">TODO Preis &lt;offen&gt;</mark></p>');
  assert.equal(md("[TODO: Ort] [TODO]"), '<p><mark class="marker">TODO: Ort</mark> <mark class="marker">TODO</mark></p>');
  assert.ok(!md("[TODO](https://example.org) [TODOist] `[TODO]`").includes("<mark"));
  assert.equal(md("[[TODO: Ort]] [[TODO]]"), '<p><mark class="marker">TODO: Ort</mark> <mark class="marker">TODO</mark></p>');
  assert.ok(!md("[[TODOS]]").includes("<mark"));
});

test("indented lists nest instead of being flattened", () => {
  assert.equal(md("1. Titel\n2. Ergebnisoffenheit:\n   - In 4.1\n   - Unter dem Zeitplan\n3. Pilotgruppe"),
    "<ol><li>Titel</li><li>Ergebnisoffenheit:<ul><li>In 4.1</li><li>Unter dem Zeitplan</li></ul></li><li>Pilotgruppe</li></ol>");
  assert.equal(md("- a\n  1. b\n  2. c\n- d"), "<ul><li>a<ol><li>b</li><li>c</li></ol></li><li>d</li></ul>");
  assert.equal(md("- a\n\t- b\n\t\t- c\n- d"), "<ul><li>a<ul><li>b<ul><li>c</li></ul></li></ul></li><li>d</li></ul>");
  assert.equal(md("- a\n    - b\n  - c\n- d"), "<ul><li>a<ul><li>b</li><li>c</li></ul></li><li>d</li></ul>");
  assert.equal(md("- a\n    - b\n  - c\n    - d"), "<ul><li>a<ul><li>b</li><li>c<ul><li>d</li></ul></li></ul></li></ul>");
  assert.equal(md("  - a\n- b\n  - c"), "<ul><li>a</li><li>b<ul><li>c</li></ul></li></ul>");
  assert.equal(md("1. <b>\n   - <img src=x> **f**"),
    "<ol><li>&lt;b&gt;<ul><li>&lt;img src=x&gt; <strong>f</strong></li></ul></li></ol>");
  assert.equal(md("- [ ] a\n  - [x] b"),
    '<ul><li class="task"><input type="checkbox" disabled> a<ul><li class="task"><input type="checkbox" disabled checked> b</li></ul></li></ul>');
});

test("numbered lists keep their numbers across interruptions", () => {
  assert.equal(md("1. a\n\n2. b\n\n\n3. c"), "<ol><li>a</li><li>b</li><li>c</li></ol>");
  assert.equal(md("1. a\n\n   - x\n   - y\n\n2. b"), "<ol><li>a<ul><li>x</li><li>y</li></ul></li><li>b</li></ol>");
  assert.equal(md("- a\n\n  1. x\n\n  2. y"), "<ul><li>a<ol><li>x</li><li>y</li></ol></li></ul>");
  assert.equal(md("1. a\n   - x\n\n   1. y\n2. b"), "<ol><li>a<ul><li>x</li></ul><ol><li>y</li></ol></li><li>b</li></ol>");
  assert.equal(md("1. a\n\nText\n\n2. b"), '<ol><li>a</li></ol>\n<p>Text</p>\n<ol start="2"><li>b</li></ol>');
  assert.equal(md("1. a\n\n5. b"), '<ol><li>a</li></ol>\n<ol start="5"><li>b</li></ol>');
  assert.equal(md("1. a\n2. b\n\n1. c"), "<ol><li>a</li><li>b</li></ol>\n<ol><li>c</li></ol>");
  assert.equal(md("1. a\n\n- b"), "<ol><li>a</li></ol>\n<ul><li>b</li></ul>");
  assert.equal(md("1. a\n\n"), "<ol><li>a</li></ol>");
  assert.equal(md("- a\n  1. x\n\n2. b"), '<ul><li>a<ol><li>x</li></ol></li></ul>\n<ol start="2"><li>b</li></ol>');
});

test("bullets directly below a numbered item belong to it", () => {
  assert.equal(md("1. a\n- x\n- y\n2. b"), "<ol><li>a<ul><li>x</li><li>y</li></ul></li><li>b</li></ol>");
  assert.equal(md("1. a\n- x\n  - z\n\n2. b"), "<ol><li>a<ul><li>x<ul><li>z</li></ul></li></ul></li><li>b</li></ol>");
  assert.equal(md("- a\n  1. x\n  - y\n  2. z\n- b"),
    "<ul><li>a<ol><li>x<ul><li>y</li></ul></li><li>z</li></ol></li><li>b</li></ul>");
  assert.equal(md("- a\n    1. x\n  - c\n- d"), "<ul><li>a<ol><li>x</li></ol><ul><li>c</li></ul></li><li>d</li></ul>");
  assert.equal(md("- a\n1. x\n2. y"), "<ul><li>a</li></ul>\n<ol><li>x</li><li>y</li></ol>");
  assert.equal(md("1. a\n\n- b\n\n2. c"), '<ol><li>a</li></ol>\n<ul><li>b</li></ul>\n<ol start="2"><li>c</li></ol>');
});

test("flat lists and task lists stay flat", () => {
  assert.equal(md("1. a\n2. b\n3. c"), "<ol><li>a</li><li>b</li><li>c</li></ol>");
  assert.equal(md("  - a\n  - b"), "<ul><li>a</li><li>b</li></ul>");
  assert.equal(md("- a\n - b\n- c"), "<ul><li>a</li><li>b</li><li>c</li></ul>");
  assert.equal(md("  - a\n- b"), "<ul><li>a</li><li>b</li></ul>");
  assert.equal(md("- [ ] a\n- [x] b"),
    '<ul><li class="task"><input type="checkbox" disabled> a</li><li class="task"><input type="checkbox" disabled checked> b</li></ul>');
});

test("normal formatting", () => {
  assert.equal(md("**fett** und *kursiv*"), "<p><strong>fett</strong> und <em>kursiv</em></p>");
  assert.equal(md("# T"), "<h2>T</h2>");
  assert.equal(md("- a\n- b"), "<ul><li>a</li><li>b</li></ul>");
  assert.equal(md("1. a"), "<ol><li>a</li></ol>");
  assert.ok(md("- [x] done").includes('type="checkbox" disabled checked'));
  assert.ok(md("| a | b |\n|---|---|\n| 1 | 2 |").includes("<th>a</th>"));
  assert.equal(md("---x\n"), "<p>---x</p>");
  assert.equal(md("> zitat"), "<blockquote>zitat</blockquote>");
  assert.equal(md("[[OFFEN: Datum]]"), '<p><mark class="marker">OFFEN: Datum</mark></p>');
  assert.equal(md("```\n<b>\n```"), "<pre><code>&lt;b&gt;</code></pre>");
  assert.equal(md("<!-- c -->\ntext"), "<p>text</p>");
});

if (failed) { console.log(`${failed} failed`); process.exit(1); }
console.log("all passed");
