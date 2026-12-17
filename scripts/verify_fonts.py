#!/usr/bin/env python3
"""Automated integrity & OpenType verification script for Jiuchenggong Ouyang Kai."""
import os
import sys
from fontTools.ttLib import TTFont

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EDITIONS = [
    ("JiuchenggongOuyangKai_V8_SongLean", 300),
    ("JiuchenggongOuyangKai_V8_Regular", 400),
    ("JiuchenggongOuyangKai_V8_MingBold", 700),
    ("JiuchenggongOuyangKai_V8_Text", 400),
]
REQUIRED_TABLES = {"cmap", "glyf", "head", "hhea", "hmtx", "maxp", "name", "OS/2", "post", "vhea", "vmtx", "gasp", "GSUB", "GPOS"}
SAMPLE_CHARS = "九成宫醴泉铭欧阳询岳阳楼记斯神时明晖得百巴阴唱语喆堃淼曦——……·～〈〉℃"


def check_font(path, expected_weight):
    assert os.path.exists(path), f"Missing font file: {path}"
    font = TTFont(path)
    tables = set(font.keys())
    missing_tables = REQUIRED_TABLES - tables
    assert not missing_tables, f"{path} missing tables: {missing_tables}"

    num_glyphs = len(font.getGlyphOrder())
    assert num_glyphs >= 12000, f"{path} glyph count too low: {num_glyphs}"
    assert font["OS/2"].usWeightClass == expected_weight, (
        f"{path} weight mismatch: got {font['OS/2'].usWeightClass}, expected {expected_weight}"
    )
    cmap = font.getBestCmap()
    missing_chars = [ch for ch in SAMPLE_CHARS if ord(ch) not in cmap]
    assert not missing_chars, f"{path} missing required sample characters: {missing_chars}"

    # Verify both Chinese (0x0804) and English (0x0409) family names exist
    name_tbl = font["name"]
    assert name_tbl.getName(1, 3, 1, 0x0409) is not None, f"{path} missing EN family name"
    assert name_tbl.getName(1, 3, 1, 0x0804) is not None, f"{path} missing ZH-SC family name"

    sz_mb = os.path.getsize(path) / (1024 * 1024)
    print(f"  [PASS] {os.path.basename(path):42s} | glyphs={num_glyphs} | weight={expected_weight} | {sz_mb:.2f} MB")


def main():
    print("Verifying Jiuchenggong Ouyang Kai font family (TTF + WOFF2)...")
    for stem, weight in EDITIONS:
        ttf_path = os.path.join(REPO_ROOT, "fonts", "ttf", f"{stem}.ttf")
        woff2_path = os.path.join(REPO_ROOT, "fonts", "woff2", f"{stem}.woff2")
        check_font(ttf_path, weight)
        check_font(woff2_path, weight)
    print("ALL 8 FONT BINARIES PASSED VERIFICATION!")


if __name__ == "__main__":
    main()
