// SPDX-License-Identifier: MIT
// The guideline sheets' measurements. Everything is in millimetres on the paper, so the same
// numbers draw the preview, the true-size print and the PDF pack (tools/pack.py).

/** Heights are in nib widths, the way calligraphers give them. The slant is in degrees from upright. */
export const SCRIPTS = {
  Italic: { xHeight: 5, ascender: 3, capital: 2, descender: 3, gap: 2, slant: 5 },
  Foundational: { xHeight: 4, ascender: 3, capital: 2, descender: 3, gap: 2, slant: 0 },
  Textura: { xHeight: 5, ascender: 2, capital: 2, descender: 2, gap: 1, slant: 0 },
  Uncial: { xHeight: 4, ascender: 1, capital: 0, descender: 1, gap: 2, slant: 0 },
};
export const NIBS = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5];
export const PAPERS = { portrait: [210, 297], landscape: [297, 210] };

const MARGIN = 15;
const FOOTER = 8; // Room between the last line of writing and the check line
const INK = { faint: "#c9d3e2", outer: "#9fb0c8", capital: "#a9b6cb", waist: "#6f8bb3", base: "#2f4d7a", dark: "#1d2b40", text: "#5f6b7d" };

/** A slant line through (foot, base), from top to bottom, cut off at the margins. Null if none of it is left. */
export function slantLine(foot, base, top, bottom, lean, left, right) {
  const at = (y) => foot + (base - y) * lean;
  if (lean === 0) return foot < left || foot > right ? null : { x1: foot, y1: bottom, x2: foot, y2: top };
  const yAt = (x) => base - (x - foot) / lean;
  const y1 = Math.min(bottom, yAt(left)); // Going up the page, the line moves right
  const y2 = Math.max(top, yAt(right));
  return y1 <= y2 ? null : { x1: at(y1), y1, x2: at(y2), y2 };
}

/** Everything on one sheet: lines, squares (the nib ladder) and labels. */
export function sheet(script, nib, way) {
  const hand = SCRIPTS[script];
  const [width, height] = PAPERS[way];
  const left = MARGIN;
  const right = width - MARGIN;
  const checkY = height - MARGIN - 2;
  const end = checkY - FOOTER + 2;
  const head = Math.max(hand.ascender, hand.capital) * nib;
  const xHeight = hand.xHeight * nib;
  const tall = head + xHeight + hand.descender * nib;
  const pitch = tall + hand.gap * nib;
  const count = Math.max(0, Math.floor((end - MARGIN - tall) / pitch) + 1);
  const lean = Math.tan((hand.slant * Math.PI) / 180);
  const spacing = Math.max(8, Math.round(xHeight * 0.6));

  const lines = [];
  const squares = [];
  const labels = [];
  const across = (y, colour, weight, dash) => lines.push({ x1: left, y1: y, x2: right, y2: y, colour, weight, dash });

  for (let i = 0; i < count; i++) {
    const top = MARGIN + i * pitch;
    const waist = top + head;
    const base = waist + xHeight;
    const bottom = top + tall;
    for (let foot = left - lean * (base - top); foot < right + lean * (bottom - base); foot += spacing) {
      const line = slantLine(foot, base, top, bottom, lean, left, right);
      if (line) lines.push({ ...line, colour: INK.faint, weight: 0.2 });
    }
    const named = [["asc", waist - hand.ascender * nib], ["x", waist], ["base", base], ["desc", bottom]];
    across(named[0][1], INK.outer, 0.25, [1.5, 1]);
    if (hand.capital && hand.capital !== hand.ascender) {
      const capital = waist - hand.capital * nib;
      named.push(["cap", capital]);
      across(capital, INK.capital, 0.25, [0.4, 0.8]);
    }
    across(waist, INK.waist, 0.3);
    across(base, INK.base, 0.45);
    across(bottom, INK.outer, 0.25, [1.5, 1]);
    if (i > 0) continue;
    // The first set also names its lines and shows the nib widths as a ladder of squares.
    for (const [text, y] of named) labels.push({ x: right + 1.2, y: y + 0.8, size: 2.2, text });
    for (let step = 0; step < hand.xHeight; step++) {
      squares.push({ x: left + 2 + (step % 2) * nib, y: base - (step + 1) * nib, size: nib });
    }
  }

  for (const [x1, y1, x2, y2] of [[left, checkY, left + 100, checkY], [left, checkY - 2.5, left, checkY + 2.5], [left + 100, checkY - 2.5, left + 100, checkY + 2.5]]) {
    lines.push({ x1, y1, x2, y2, colour: INK.dark, weight: 0.3 });
  }
  labels.push({ x: left + 104, y: checkY + 1, size: 3, text: "10 cm check line: measure it after printing" });
  const slant = hand.slant ? `, slant ${hand.slant}°` : "";
  const title = `${script}, ${nib} mm nib, x-height ${hand.xHeight} nib widths (${xHeight} mm)${slant}`;
  labels.push({ x: left, y: MARGIN - 5, size: 3, text: title });

  return { script, nib, way, width, height, count, xHeight, slant: hand.slant, title, lines, squares, labels, dark: INK.dark, text: INK.text };
}

export const fileName = ({ script, nib, way }) => `${script.toLowerCase()}-${nib}mm-${way}`;

/** The sheet as an SVG file that opens and prints at true size. */
export function toSvg(s) {
  const n = (value) => Number(value.toFixed(3));
  const lines = s.lines.map((l) => `<line x1="${n(l.x1)}" y1="${n(l.y1)}" x2="${n(l.x2)}" y2="${n(l.y2)}" stroke="${l.colour}" stroke-width="${l.weight}"${l.dash ? ` stroke-dasharray="${l.dash.join(" ")}"` : ""}/>`);
  const squares = s.squares.map((q) => `<rect x="${n(q.x)}" y="${n(q.y)}" width="${q.size}" height="${q.size}" fill="${s.dark}"/>`);
  const labels = s.labels.map((t) => `<text x="${n(t.x)}" y="${n(t.y)}" font-size="${t.size}">${t.text}</text>`);
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${s.width}mm" height="${s.height}mm" viewBox="0 0 ${s.width} ${s.height}" role="img" aria-label="Guideline sheet: ${s.title}">
<rect width="${s.width}" height="${s.height}" fill="#fff"/>
${lines.join("\n")}
${squares.join("\n")}
<g fill="${s.text}" font-family="Arial, Helvetica, sans-serif">${labels.join("")}</g>
</svg>
`;
}
