// Prints all the pack's sheets as JSON, for tools/pack.py.
import { NIBS, PAPERS, SCRIPTS, fileName, sheet } from "../theme/static/js/guides.js";

const all = [];
for (const script of Object.keys(SCRIPTS))
  for (const way of Object.keys(PAPERS))
    for (const nib of NIBS) {
      const one = sheet(script, nib, way);
      all.push({ ...one, file: fileName(one) });
    }
console.log(JSON.stringify(all));
