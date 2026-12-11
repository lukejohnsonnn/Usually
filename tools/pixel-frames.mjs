// Generates public/css/frames.css: the 9-slice pixel frames (cards, buttons,
// chips, inputs) as SVG data URIs. Usage: node tools/pixel-frames.mjs > public/css/frames.css
const maps = {
  // a warm, dark panel lit from above
  card: { pal: { B: "#3a2e15", H: "#2b2211", S: "#15110a" }, rows: [
    "..BBB..", ".BHHHB.", "BSSSSSB", "BSSSSSB", "BSSSSSB", ".BSSSB.", "..BBB.."] },
  // the hero panel: a full gold rim with a bright top edge
  cardgold: { pal: { G: "#b8860b", Y: "#ffd60a", S: "#171208" }, rows: [
    "..GGG..", ".GYYYG.", "GYSSSYG", "GSSSSSG", "GSSSSSG", ".GSSSG.", "..GGG.."] },
  ghost: { pal: { B: "#5c4a1f", H: "#3a2e15", S: "#1c160b", D: "#050402" }, rows: [
    "..BBB..", ".BHHHB.", "BSSSSSB", "BSSSSSB", "BSSSSSB", "BDDDDDB", ".BDDDB.", "..BBB.."], slice: "3 3 4 3" },
  ghostdown: { pal: { B: "#5c4a1f", S: "#120e07" }, rows: [
    "..BBB..", ".BSSSB.", "BSSSSSB", "BSSSSSB", "BSSSSSB", ".BSSSB.", "..BBB.."] },
  primary: { pal: { Y: "#ffd60a", H: "#fff3a3", D: "#b97a00", E: "#7a4c00" }, rows: [
    "..YYY..", ".YHHHY.", "YHYYYYY", "YYYYYYY", "YYYYYYY", "DYYYYYD", "EDDDDDE", ".EEEEE."], slice: "3 3 4 3" },
  primarydown: { pal: { Y: "#f2c400", D: "#b97a00" }, rows: [
    "..YYY..", ".YYYYY.", "YYYYYYY", "YYYYYYY", "YYYYYYY", ".DYYYD.", "..DDD.."] },
  chip: { pal: { B: "#7a5f18", S: "#261d05" }, rows: [
    "..BBB..", ".BSSSB.", "BSSSSSB", "BSSSSSB", "BSSSSSB", ".BSSSB.", "..BBB.."] },
  input: { pal: { B: "#4d3f1c", S: "#0b0804", D: "#000000" }, rows: [
    "..BBB..", ".BDDDB.", "BSSSSSB", "BSSSSSB", "BSSSSSB", ".BSSSB.", "..BBB.."] },
  inputfocus: { pal: { B: "#ffd60a", S: "#0b0804", D: "#000000" }, rows: [
    "..BBB..", ".BDDDB.", "BSSSSSB", "BSSSSSB", "BSSSSSB", ".BSSSB.", "..BBB.."] },
  toast: { pal: { Y: "#ffd60a", H: "#fff3a3" }, rows: [
    "..YYY..", ".YHHHY.", "YYYYYYY", "YYYYYYY", "YYYYYYY", ".YYYYY.", "..YYY.."] },
  sheet: { pal: { G: "#b8860b", Y: "#ffd60a", S: "#15110a" }, rows: [
    "..GGG..", ".GYYYG.", "GYSSSYG", "GSSSSSG", "GSSSSSG", ".GSSSG.", "..GGG.."] },
  // a recessed well: stats, the comb's bed
  well: { pal: { B: "#2b2211", D: "#000000", S: "#0b0804" }, rows: [
    "..BBB..", ".BDDDB.", "BDSSSDB", "BSSSSSB", "BSSSSSB", ".BSSSB.", "..BBB.."] },
};
let css = ":root {\n";
for (const [name, m] of Object.entries(maps)) {
  const w = m.rows[0].length, h = m.rows.length;
  let rects = "";
  m.rows.forEach((r, y) => [...r].forEach((c, x) => { if (m.pal[c]) rects += `<rect x='${x}' y='${y}' width='1' height='1' fill='${m.pal[c]}'/>`; }));
  const svg = `<svg xmlns='http://www.w3.org/2000/svg' width='${w}' height='${h}' shape-rendering='crispEdges'>${rects}</svg>`;
  const uri = "data:image/svg+xml," + svg.replace(/#/g, "%23").replace(/</g, "%3C").replace(/>/g, "%3E");
  css += `  --px-${name}: url("${uri}") ${m.slice || "3"} fill;\n`;
}
css += "}\n";
process.stdout.write(css);
