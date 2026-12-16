// node build.mjs → ../../fisi_gui/static/vendor/codemirror.js (+ licence file).
// Versions are pinned in package.json and package-lock.json; rebuild with `npm ci && npm run build`.
import { build } from "esbuild";
import { copyFileSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const out = join(here, "../../fisi_gui/static/vendor");
const pkg = JSON.parse(readFileSync(join(here, "package.json"), "utf-8"));
const banner = `/* CodeMirror 6 (MIT), bundled for FISI: ${Object.entries(pkg.dependencies).map(([k, v]) => `${k}@${v}`).join(", ")}. Licence: LICENSE-codemirror.txt. Source: facharbeit/gui/vendor-src/codemirror */`;
await build({ entryPoints: [join(here, "entry.js")], bundle: true, format: "esm", minify: true, target: "es2020",
  outfile: join(out, "codemirror.js"), banner: { js: banner }, legalComments: "none" });
copyFileSync(join(here, "node_modules/@codemirror/view/LICENSE"), join(out, "LICENSE-codemirror.txt"));
writeFileSync(join(here, ".built"), "");
