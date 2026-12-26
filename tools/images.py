"""Make the web copies of a photo or scan: one large image and one thumbnail.

    python tools/images.py "C:/path/to/original.jpg" my-piece

The original isn't changed. The copies carry no metadata, so a photo's GPS location,
date and camera details never reach the site.
"""

import argparse
import io
import re
import sys
from pathlib import Path

from PIL import Image, ImageCms, ImageOps, UnidentifiedImageError

IMAGES = Path(__file__).resolve().parent.parent / "content" / "images"
LARGE = 2000  # Longest side in pixels
THUMB = 1200
QUALITY = 85


def prepare(original: Image.Image) -> Image.Image:
    """A copy that looks the same as the original, in plain sRGB with no metadata."""
    image = ImageOps.exif_transpose(original)  # Before the rotation tag is dropped
    profile = image.info.get("icc_profile")
    if image.has_transparency_data:
        image = image.convert("RGBA")
        backing = Image.new("RGB", image.size, "white")
        backing.paste(image, mask=image.getchannel("A"))
        image = backing
    elif image.mode == "P":
        image = image.convert("RGB")
    if profile:
        source = ImageCms.ImageCmsProfile(io.BytesIO(profile))
        image = ImageCms.profileToProfile(image, source, ImageCms.createProfile("sRGB"), outputMode="RGB")
    # Pillow can carry some metadata, such as comments, into the saved file. Pixels alone can't.
    clean = Image.new("RGB", image.size)
    clean.paste(image.convert("RGB"))
    return clean


def shrink(image: Image.Image, longest: int) -> Image.Image:
    """A copy whose longest side is at most `longest`. Small images are never enlarged."""
    copy = image.copy()
    copy.thumbnail((longest, longest), Image.Resampling.LANCZOS)
    return copy


def make_copies(original: Path, name: str, folder: Path) -> list[Path]:
    with Image.open(original) as opened:
        image = prepare(opened)
    folder.mkdir(parents=True, exist_ok=True)
    made = []
    for suffix, longest in (("", LARGE), ("-thumb", THUMB)):
        path = folder / f"{name}{suffix}.jpg"
        shrink(image, longest).save(path, quality=QUALITY, optimize=True, progressive=True)
        made.append(path)
    return made


def main() -> None:
    parser = argparse.ArgumentParser(description="Make the web copies of a photo or scan.")
    parser.add_argument("original", type=Path)
    parser.add_argument("name", help="lower-case letters, numbers and hyphens, such as italic-alphabet")
    parser.add_argument("--section", choices=["calligraphy", "code", "maths", "pages"], default="calligraphy")
    args = parser.parse_args()
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", args.name):
        parser.error("name can only have lower-case letters, numbers and single hyphens")
    try:
        made = make_copies(args.original, args.name, IMAGES / args.section)
    except FileNotFoundError:
        sys.exit(f"No file at {args.original}")
    except UnidentifiedImageError:
        sys.exit(f"Can't read {args.original.name} as an image. Export it as JPEG, PNG or TIFF first.")
    for path in made:
        print(f"{path}  {path.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
