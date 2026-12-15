"""Encode the supplied hero and produce static excerpts from public project media."""

import argparse
from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parents[1]


def encode_webp(image, destination, quality):
    image.convert("RGB").save(ROOT / destination, "WEBP", quality=quality, method=6)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--hero", type=Path, required=True, help="Supplied Reference A PNG")
    parser.add_argument("--kestrel", type=Path, required=True, help="PNG frame at 00:09.333 from the pinned Kestrel demo MP4")
    parser.add_argument("--snapnotes", type=Path, required=True, help="Pinned SnapNotes screenshot PNG")
    args = parser.parse_args()

    with Image.open(args.hero) as image:
        if image.size != (2172, 724):
            parser.error("Reference A must be the original 2172 × 724 image.")
        encode_webp(image, "assets/hero/sculptural-engineering.webp", 95)

    with Image.open(args.kestrel) as image:
        if image.size != (1280, 720):
            parser.error("The Kestrel demo frame must be 1280 × 720.")
        # Frame the scan table and structure inspector, leaving the demo target outside.
        encode_webp(image.crop((301, 46, 1210, 326)), "assets/projects/kestrel-structure.webp", 95)

    with Image.open(args.snapnotes) as image:
        # Keep the selection and result panels from the published screenshot.
        encode_webp(image.crop((153, 133, 904, 759)), "assets/projects/snapnotes-capture.webp", 95)


if __name__ == "__main__":
    main()
