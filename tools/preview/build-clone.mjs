// Builds a self-contained, playable clone of the site for previewing a change
// before it ships: one HTML page (game, server and styles inline) plus img/.
// Usage: node tools/preview/build-clone.mjs <out-dir>
import { build } from "esbuild";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, "../..");
const out = path.resolve(process.argv[2] || "clone");
fs.mkdirSync(path.join(out, "img"), { recursive: true });

const stub = path.join(here, "node-stub.js");
const res = await build({
  entryPoints: [path.join(here, "entry.js")], bundle: true, format: "iife", platform: "browser", target: "es2022",
  minify: true, write: false, alias: { "node:fs": stub, "node:path": stub }, legalComments: "none",
});
let js = res.outputFiles[0].text
  .replaceAll('"/img/', '"img/').replaceAll("`/img/", "`img/").replaceAll(" /img/", " img/")
  .replaceAll('href:"/privacy"', 'href:"https://honeydle.com/privacy",target:"_blank",rel:"noopener"')
  .replaceAll("</script", "<\\/script");

const font = (f) => `url("data:font/woff2;base64,${fs.readFileSync(path.join(root, "public/fonts", f)).toString("base64")}")`;
let css = ["frames.css", "art.css", "app.css"].map((f) => fs.readFileSync(path.join(root, "public/css", f), "utf8")).join("\n")
  .replace(/url\("\/fonts\/([^"]+)"\)/g, (_, f) => font(f));

for (const f of fs.readdirSync(path.join(root, "public/img"))) {
  if (/^bee-.*\.png$/.test(f)) fs.copyFileSync(path.join(root, "public/img", f), path.join(out, "img", f));
}

const html = `<title>Honeydle makeover preview</title>
<meta name="claude:search" content="A playable preview of the redesigned Honeydle daily trivia game. Play the seven-round Daily, the Hive Hunt bonus and past games with the new look: a warm night-time hive, pixel bees and honey. Nothing here is saved or sent to the live site.">
<meta name="claude:viewport-fit-sides" content="cover">
<style>
${css}
</style>
<div class="hive-bg" id="hive-bg" aria-hidden="true"></div>
<div id="app"><main class="screen home"><p class="loading">Loading</p></main></div>
<script>
${js}
</script>
`;
fs.writeFileSync(path.join(out, "index.html"), html);
console.log(`clone: ${out}/index.html ${(html.length / 1024).toFixed(0)} KB, ${fs.readdirSync(path.join(out, "img")).length} images`);
