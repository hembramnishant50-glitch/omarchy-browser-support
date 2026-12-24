#!/usr/bin/env python3
"""Build the one-glyph icon font used by the Vivaldi menu rows.

Omarchy menu rows render their `icon` field as TEXT in the row font, so an
image icon is impossible — but a row may override the font family via
`iconFont`. This script turns Vivaldi's official circular V emblem (from
assets/vivaldi-app-icon.svg) into a tiny TTF so the menu row shows the real
Vivaldi mark instead of a generic Chromium swirl.

Output: assets/OmarchyVivaldiIcon.ttf  (glyph at U+E100, a BMP private-use
codepoint unused by Nerd Fonts, Adwaita Sans, and Omarchy's own font)

Rebuild with:
  python3 assets/build-vivaldi-icon-font.py
  # or without installing fonttools globally:
  uv run --with fonttools python3 assets/build-vivaldi-icon-font.py
"""

import os
import re
import sys

from fontTools.fontBuilder import FontBuilder
from fontTools.pens.areaPen import AreaPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.svgLib.path import parse_path

FAMILY = "OmarchyVivaldiIcon"
GLYPH_NAME = "vivaldiMark"
GLYPH_CODEPOINT = 0xE100  # BMP PUA, unused by Nerd Fonts / Adwaita Sans / omarchy
UPM = 1000
SRC_SVG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vivaldi-app-icon.svg")
OUT_TTF = os.path.join(os.path.dirname(os.path.abspath(__file__)), "OmarchyVivaldiIcon.ttf")

# Match Helium's optical size inside the 1000-UPM em square (ascender 800,
# descender -200, line-box centre 300 above baseline).
MARK_HEIGHT_UNITS = 726.0
LINE_CENTRE = 300.0
CIRCLE_CENTRE = 12.0
CIRCLE_DIAMETER = 18.0  # r=9 in the 24x24 viewBox


def extract_emblem_path(svg_path):
    """Return the white circular-V emblem path (second <path>) from the SVG."""
    with open(svg_path, "r", encoding="utf-8") as fh:
        svg = fh.read()
    paths = re.findall(r'\bd="([^"]+)"', svg)
    if len(paths) < 2:
        sys.exit(f"expected at least 2 paths in {svg_path}, found {len(paths)}")
    return paths[1]


def build():
    emblem_d = extract_emblem_path(SRC_SVG)
    scale = MARK_HEIGHT_UNITS / CIRCLE_DIAMETER

    # Measure ink bounds first so we can shift lsb=0 and set advance=ink_width.
    bp = BoundsPen(None)
    tx_initial = (scale, 0, 0, -scale, -CIRCLE_CENTRE * scale, LINE_CENTRE + CIRCLE_CENTRE * scale)
    parse_path(emblem_d, TransformPen(bp, tx_initial))
    x_min, y_min, x_max, y_max = bp.bounds
    cy = (y_min + y_max) / 2.0
    tx_final = (
        scale,
        0,
        0,
        -scale,
        -CIRCLE_CENTRE * scale - x_min,
        LINE_CENTRE + CIRCLE_CENTRE * scale - (cy - LINE_CENTRE),
    )
    advance = int(round(x_max - x_min))

    # Parse the two subpaths individually so the outer circle and inner V have
    # guaranteed opposite winding regardless of the source SVG path orientation.
    tt_pen = TTGlyphPen(None)
    subpaths = [p.strip() for p in re.split(r'(?=M)', emblem_d) if p.strip()]
    if len(subpaths) != 2:
        sys.exit(f"expected 2 subpaths (circle + V), got {len(subpaths)}")

    outer_d, inner_d = subpaths

    def signed_area(d):
        ap = AreaPen()
        parse_path(d, TransformPen(ap, tx_final))
        return ap.value

    outer_area = signed_area(outer_d)
    inner_area = signed_area(inner_d)

    # In TrueType, outer contours are clockwise (negative area) and holes are
    # counter-clockwise (positive area).
    if outer_area < 0:
        parse_path(outer_d, TransformPen(Cu2QuPen(tt_pen, 1.0, reverse_direction=False), tx_final))
    else:
        parse_path(outer_d, TransformPen(Cu2QuPen(tt_pen, 1.0, reverse_direction=True), tx_final))

    if inner_area > 0:
        parse_path(inner_d, TransformPen(Cu2QuPen(tt_pen, 1.0, reverse_direction=False), tx_final))
    else:
        parse_path(inner_d, TransformPen(Cu2QuPen(tt_pen, 1.0, reverse_direction=True), tx_final))

    mark = tt_pen.glyph()
    empty = TTGlyphPen(None).glyph()

    fb = FontBuilder(UPM, isTTF=True)
    fb.setupGlyphOrder([".notdef", "space", GLYPH_NAME])
    fb.setupCharacterMap({0x20: "space", GLYPH_CODEPOINT: GLYPH_NAME})
    fb.setupGlyf({".notdef": empty, "space": empty, GLYPH_NAME: mark})
    fb.setupHorizontalMetrics({
        ".notdef": (UPM, 0),
        "space": (UPM, 0),
        GLYPH_NAME: (advance, 0),
    })
    fb.setupHorizontalHeader(ascent=800, descent=-200)
    fb.setupNameTable({
        "familyName": FAMILY,
        "styleName": "Regular",
        "fullName": FAMILY,
        "psName": f"{FAMILY}-Regular",
        "version": "1.0",
        "copyright": "Vivaldi emblem path from official Vivaldi brand mark (vivaldi.com)",
    })
    fb.setupOS2(
        sTypoAscender=800, sTypoDescender=-200, sTypoLineGap=0,
        usWinAscent=800, usWinDescent=200,
    )
    fb.setupPost()
    # Fixed timestamp for byte-reproducibility (2026-01-01 in 1904 epoch).
    fb.font["head"].created = 3850070400
    fb.font["head"].modified = 3850070400
    fb.save(OUT_TTF)
    print(
        f"wrote {OUT_TTF} ({os.path.getsize(OUT_TTF)} bytes), "
        f"glyph U+{GLYPH_CODEPOINT:04X} in family '{FAMILY}', "
        f"outer_area={outer_area:.1f} inner_area={inner_area:.1f}"
    )


if __name__ == "__main__":
    build()
