import assert from "node:assert/strict";
import { test } from "node:test";
import { NIBS, PAPERS, SCRIPTS, sheet, slantLine, toSvg } from "../theme/static/js/guides.js";

const near = (a, b) => assert.ok(Math.abs(a - b) < 1e-9, `${a} is not ${b}`);
const level = (s, colour) => s.lines.filter((l) => l.colour === colour && l.y1 === l.y2).map((l) => l.y1);
const all = Object.keys(SCRIPTS).flatMap((script) => Object.keys(PAPERS).flatMap((way) => NIBS.map((nib) => sheet(script, nib, way))));

test("italic with a 4 mm nib is measured from the top margin", () => {
  const s = sheet("Italic", 4, "portrait");
  const [waist, nextWaist] = level(s, "#6f8bb3");
  const [base] = level(s, "#2f4d7a");
  near(waist, 15 + 12);
  near(base - waist, 20);
  near(nextWaist - waist, (3 + 5 + 3 + 2) * 4);
  assert.equal(s.squares.length, 5);
});

test("all 72 sheets have writing lines, and nothing leaves the margins", () => {
  assert.equal(all.length, 72);
  for (const s of all) {
    assert.ok(s.count >= 2, s.title);
    for (const l of s.lines) {
      for (const x of [l.x1, l.x2]) assert.ok(x >= 15 - 1e-9 && x <= s.width - 15 + 1e-9, `${s.title}: x ${x}`);
      for (const y of [l.y1, l.y2]) assert.ok(y >= 15 - 1e-9 && y <= s.height - 14, `${s.title}: y ${y}`);
    }
  }
});

test("the writing stays clear of the check line", () => {
  for (const s of all) assert.ok(Math.max(...level(s, "#9fb0c8")) <= s.height - 23 + 1e-9, s.title);
});

test("the check line is 10 cm", () => {
  for (const s of all) assert.equal(s.lines.filter((l) => l.colour === "#1d2b40" && l.x2 - l.x1 === 100).length, 1);
});

test("slant lines keep their angle when a margin cuts them", () => {
  const lean = Math.tan((5 * Math.PI) / 180);
  for (const foot of [14, 15, 100, 194, 196]) {
    const l = slantLine(foot, 47, 15, 59, lean, 15, 195);
    if (l) near((l.x2 - l.x1) / (l.y1 - l.y2), lean);
  }
  assert.equal(slantLine(5, 47, 15, 59, lean, 15, 195), null);
});

test("uncial has no capital line, and the SVG is true size", () => {
  const s = sheet("Uncial", 3, "landscape");
  assert.equal(level(s, "#a9b6cb").length, 0);
  assert.match(toSvg(s), /width="297mm" height="210mm" viewBox="0 0 297 210"/);
});
