// Small, safe Markdown subset. Everything is escaped first; only the tags below are produced.

export function esc(s) {
  return String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}

// Emphasis, markers: runs on already escaped text that contains no code spans and no links.
function fmt(s) {
  const text = s
    .replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>")
    .replace(/(^|[\s(])\*([^*\s][^*]*)\*/g, "$1<em>$2</em>");
  if (!text.includes("]")) return text;
  return text.replace(/\[\[(OFFEN|NACHWEIS|QUELLE|PRÜFEN|TODO)(?::([^\]]{0,1000}))?\]\]|(?<!\[)\[(TODO(?=[\s:\]])[^\]\n]{0,1000})\](?!\()/g,
    (_, kind, rest, todo) => `<mark class="marker">${todo || kind}${rest ? ":" + rest : ""}</mark>`);
}

// Tokens are found on the RAW text: code spans stay literal, link targets are never formatted.
// Link text allows one level of [..] and is length-bounded (keeps the scan linear); the URL is bounded too.
const TOKEN = /`([^`\n]+)`|\[((?:[^\[\]\n]|\[[^\[\]\n]{0,200}\]){1,200})\]\((https?:\/\/[^\s)]{1,2000})\)/g;

// Code spans and links are cut out into numbered slots (NUL-delimited) so that emphasis can still span them
// but never touch their content. NUL is stripped from the input first, so text cannot forge a slot.
function inline(s, depth = 0) {
  const slots = [];
  const put = html => "\u0000" + (slots.push(html) - 1) + "\u0000";
  const text = String(s).replace(/\u0000/g, "").replace(TOKEN, (_, code, label, href) => {
    if (code !== undefined) return put(`<code>${esc(code)}</code>`);
    const url = esc(href);                       // esc() also neutralises quotes, so the attribute cannot be left
    return put(`<a href="${url}" title="${url}" target="_blank" rel="noopener noreferrer">${depth < 2 ? inline(label, depth + 1) : esc(label)}</a>`);
  });
  return fmt(esc(text)).replace(/\u0000(\d+)\u0000/g, (_, i) => slots[Number(i)]);
}

const BLOCK_START = /^(#{1,4}\s|```|\s*\||\s*([-*]|\d+\.)\s|>)/;

const LIST_ITEM = /^\s*([-*]|\d+\.)\s+/;
const indent = line => line.match(/^\s*/)[0].replace(/\t/g, "    ").length;

const isNumbered = line => /^\s*\d+\./.test(line);
const itemNumber = line => Number(line.match(/^\s*(\d{1,9})\./)?.[1] ?? NaN);

// Index of the list item at line i or after the blank lines there; i itself if something else follows.
function nextItem(lines, i) {
  let k = i;
  while (k < lines.length && !lines[k].trim()) k++;
  return k < lines.length && LIST_ITEM.test(lines[k]) ? k : i;
}

// Renders the list starting at line i and returns [html, next line]. An item indented two or more columns
// deeper than the one above becomes a list inside it; an item indented less than min belongs to the enclosing list.
// Bullets directly below a numbered item belong to it even without indentation; otherwise a change between
// bullets and numbers ends the list. After blank lines a numbered list only goes on with the number that follows;
// anything else is a new list.
function list(lines, i, min) {
  const numbered = isNumbered(lines[i]);
  const tag = numbered ? "ol" : "ul";
  const first = itemNumber(lines[i]);
  const start = first >= 0 && first !== 1 ? ` start="${first}"` : "";
  let number = first;
  let html = "";
  while (i < lines.length && LIST_ITEM.test(lines[i]) && indent(lines[i]) >= min && isNumbered(lines[i]) === numbered) {
    const own = indent(lines[i]);
    const item = lines[i++].replace(LIST_ITEM, "");
    const box = item.match(/^\[([ xX])\]\s+(.*)$/);
    html += box
      ? `<li class="task"><input type="checkbox" disabled${box[1] === " " ? "" : " checked"}> ${inline(box[2])}`
      : `<li>${inline(item)}`;
    let k = nextItem(lines, i);
    while (k < lines.length && LIST_ITEM.test(lines[k])) {
      const flatBullet = numbered && k === i && !isNumbered(lines[k]) && indent(lines[k]) >= own;
      if (indent(lines[k]) < own + 2 && !flatBullet) break;
      const [nested, next] = list(lines, k, flatBullet ? own : own + 2);
      html += nested;
      i = next;
      k = nextItem(lines, i);
    }
    html += "</li>";
    number++;
    if (k > i && indent(lines[k]) >= min && itemNumber(lines[k]) === number) i = k;
  }
  return [`<${tag}${start}>${html}</${tag}>`, i];
}

export function renderMarkdown(src) {
  const lines = String(src).replace(/\r/g, "").split("\n");
  const out = [];
  let i = 0;
  if (lines[0] === "---") {                       // YAML front matter: show as a quiet block
    const end = lines.indexOf("---", 1);
    if (end > 0) {
      out.push(`<pre class="frontmatter"><code>${esc(lines.slice(1, end).join("\n"))}</code></pre>`);
      i = end + 1;
    }
  }
  while (i < lines.length) {
    const line = lines[i];
    if (/^```/.test(line)) {
      const buf = [];
      i++;
      while (i < lines.length && !/^```/.test(lines[i])) buf.push(lines[i++]);
      i++;
      out.push(`<pre><code>${esc(buf.join("\n"))}</code></pre>`);
      continue;
    }
    const h = line.match(/^(#{1,4})\s+(.*)$/);
    if (h) { const n = Math.min(h[1].length + 1, 5); out.push(`<h${n}>${inline(h[2])}</h${n}>`); i++; continue; }
    if (/^\s*\|.*\|\s*$/.test(line) && i + 1 < lines.length && /^\s*\|[\s:|-]+\|\s*$/.test(lines[i + 1])) {
      const cells = l => l.trim().replace(/^\||\|$/g, "").split("|").map(c => inline(c.trim()));
      // A wide table scrolls sideways; without tabindex the keyboard cannot reach what is cut off.
      let html = '<div class="table-wrap" tabindex="0" role="group" aria-label="Tabelle"><table><thead><tr>' + cells(line).map(c => `<th>${c}</th>`).join("") + "</tr></thead><tbody>";
      i += 2;
      while (i < lines.length && /^\s*\|.*\|\s*$/.test(lines[i])) {
        html += "<tr>" + cells(lines[i++]).map(c => `<td>${c}</td>`).join("") + "</tr>";
      }
      out.push(html + "</tbody></table></div>");
      continue;
    }
    if (LIST_ITEM.test(line)) {
      const [html, next] = list(lines, i, 0);
      out.push(html);
      i = next;
      continue;
    }
    if (/^>\s?/.test(line)) {
      const buf = [];
      while (i < lines.length && /^>\s?/.test(lines[i])) buf.push(lines[i++].replace(/^>\s?/, ""));
      out.push(`<blockquote>${inline(buf.join(" "))}</blockquote>`);
      continue;
    }
    if (/^\s*(---|\*\*\*)\s*$/.test(line)) { out.push("<hr>"); i++; continue; }
    if (/^<!--/.test(line.trim())) {              // HTML comments are content of the file, never markup
      while (i < lines.length && !/-->/.test(lines[i])) i++;
      i++;
      continue;
    }
    if (!line.trim()) { i++; continue; }
    const buf = [];
    while (i < lines.length && lines[i].trim() && !BLOCK_START.test(lines[i])) buf.push(lines[i++]);
    if (!buf.length) buf.push(lines[i++]);
    out.push(`<p>${buf.map(inline).join("<br>")}</p>`);
  }
  return out.join("\n");
}
