"""Make the guideline pack: every sheet as a true-size PDF, in one zip.

    python tools/pack.py

The measurements come from theme/static/js/guides.js, the same ones the generator on the
Resources page uses. That needs Node. Run this again after changing a script's proportions.
"""

import json
import subprocess
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "content" / "pdfs" / "guideline-sheets.zip"
POINTS = 72 / 25.4  # PDF points in a millimetre
README = """Calligraphy guideline sheets

A4 sheets for Italic, Foundational, Textura and Uncial, for nibs from 1 to 5 mm.

Print at actual size (100%), not "fit to page". Then measure the line at the foot
of the sheet: it should be exactly 10 cm.

Free under CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
Print them, share them with a class or adapt them, with credit. Please don't sell them.

https://willendeavor.github.io/resources/
"""


def sheets() -> list[dict]:
    script = ROOT / "tools" / "sheets.mjs"
    return json.loads(subprocess.run(["node", script], capture_output=True, check=True, encoding="utf-8").stdout)


def colour(value: str) -> str:
    return " ".join(f"{int(value[i:i + 2], 16) / 255:.3f}" for i in (1, 3, 5))


def drawing(sheet: dict) -> bytes:
    """The page's drawing commands, in millimetres measured down from the top left."""
    out = [f"{POINTS:.6f} 0 0 {-POINTS:.6f} 0 {sheet['height'] * POINTS:.4f} cm"]
    for line in sheet["lines"]:
        dash = " ".join(map(str, line.get("dash", [])))
        out.append(f"{colour(line['colour'])} RG {line['weight']} w [{dash}] 0 d "
                   f"{line['x1']:.4f} {line['y1']:.4f} m {line['x2']:.4f} {line['y2']:.4f} l S")
    out.append(f"{colour(sheet['dark'])} rg")
    out += [f"{s['x']:.4f} {s['y']:.4f} {s['size']} {s['size']} re f" for s in sheet["squares"]]
    out.append(f"{colour(sheet['text'])} rg")
    for label in sheet["labels"]:
        text = label["text"].replace("\\", r"\\").replace("(", r"\(").replace(")", r"\)")
        out.append(f"BT /F {label['size']} Tf 1 0 0 -1 {label['x']:.4f} {label['y']:.4f} Tm ({text}) Tj ET")
    return "\n".join(out).encode("cp1252")


def pdf(sheet: dict) -> bytes:
    commands = drawing(sheet)
    title = sheet["title"].replace("(", r"\(").replace(")", r"\)").encode("cp1252")
    size = f"{sheet['width'] * POINTS:.4f} {sheet['height'] * POINTS:.4f}".encode()
    objects = [
        # PrintScaling asks the print dialog to start at actual size.
        b"<< /Type /Catalog /Pages 2 0 R /ViewerPreferences << /PrintScaling /None >> >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 " + size + b"] /Contents 4 0 R /Resources << /Font << /F 5 0 R >> >> >>",
        b"<< /Length " + str(len(commands)).encode() + b" >>\nstream\n" + commands + b"\nendstream",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>",
        b"<< /Title (" + title + b") >>",
    ]
    out = bytearray(b"%PDF-1.6\n%\xe2\xe3\xcf\xd3\n")
    places = []
    for number, body in enumerate(objects, 1):
        places.append(len(out))
        out += str(number).encode() + b" 0 obj\n" + body + b"\nendobj\n"
    start = len(out)
    out += f"xref\n0 {len(objects) + 1}\n0000000000 65535 f \n".encode()
    out += b"".join(f"{place:010d} 00000 n \n".encode() for place in places)
    out += f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R /Info 6 0 R >>\nstartxref\n{start}\n%%EOF\n".encode()
    return bytes(out)


def main() -> None:
    PACK.parent.mkdir(parents=True, exist_ok=True)
    files = {"Read me.txt": README.replace("\n", "\r\n").encode()}
    for sheet in sheets():
        files[f"{sheet['script']}/{sheet['way'].title()}/{sheet['file']}.pdf"] = pdf(sheet)
    with zipfile.ZipFile(PACK, "w", zipfile.ZIP_DEFLATED) as pack:
        for name, data in files.items():
            # A fixed date, so an unchanged pack makes an identical zip.
            pack.writestr(zipfile.ZipInfo(f"Guideline sheets/{name}", (2026, 1, 1, 0, 0, 0)), data, zipfile.ZIP_DEFLATED)
    print(f"{PACK}  {len(files) - 1} sheets, {PACK.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
