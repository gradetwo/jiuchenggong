# Jiuchenggong Ouyang Kai (九成宫欧楷)

An open-source Chinese Regular Script (*Kaishu*) typeface family modeled on Tang Dynasty calligrapher **Ouyang Xun's** masterpiece *Stele of Jiuchenggong Liquanming* (《九成宫醴泉铭》), combining empirical Song-rubbing stroke DNA with modern vector sculpting and per-glyph optical weight uniformization.

> 中文主文档请见 [README.md](README.md)

## Family Overview (v8.4.0 · 12,222 Glyphs · TTF + WOFF2)

| Edition | Chinese Name | CSS Weight | Use Case |
| :--- | :--- | :---: | :--- |
| **SongLean** | 宋拓瘦峭 | `300` (Light) | Classical vertical scrolls, poetry, refined display |
| **Regular** | 标准常规 | `400` (Regular) | General headings, editorial titles, posters |
| **MingBold** | 明清厚重 | `700` (Bold) | Bold headlines, book covers, stele-inspired display |
| **Text** | 小字光学版 | `400` (Text Optical) | 12–18pt long-form body reading on screen & print |

## Key Features
- **Empirical Song-Rubbing DNA**: Brush-tip archetypes extracted from 1,097 Song-rubbing characters of *Jiuchenggong Liquanming*.
- **12-Class Calligraphic Stroke Sculpting**: Distinct *fuzhou* arched horizontals, suspended/dewdrop verticals, four-dot rhythms, and radical interlocking.
- **Per-Glyph Optical Stem-Width Uniformization (v8.3)**: Measures every glyph's native median stroke half-width and adapts offsets to maintain rock-solid page gray value across sparse and dense Hanzi.
- **Zero-Pinhole Solid Strokes & Anti-Pinch Floor**: Per-stroke `skia-pathops` boolean union guarantees solid stroke intersections and zero broken thin strokes.
- **Rich OpenType Layout**: `calt` / `salt` / `aalt` contextual alternates, `vert` / `vhal` / `vpal` vertical typesetting, `halt` / `palt` / `kern`, `ss01` centered punctuation, and `tnum` / `pnum` brush-styled numerals.

## Quick Start (Web)
Include `css/jiuchenggong-ouyang-kai.css` or open `demo/index.html` in any modern browser.

## Licensing & Provenance
This repository combines open-source and public-domain components. See [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md) for full compliance details:
- **Font Distribution**: [SIL Open Font License 1.1](licenses/OFL-1.1.txt)
- **Base 9,574 Hanzi Outlines**: Derived from [MakeMeAHanzi](https://github.com/skishore/makemeahanzi) (`graphics.txt`) under the [Arphic Public License (1999)](licenses/ARPHICPL.txt)
- **Extended 2,450 CJK & Punctuation**: Derived from [Noto Serif CJK](https://github.com/notofonts/noto-cjk) under the [SIL Open Font License 1.1](licenses/OFL-1.1.txt)
- **Song Rubbing Reference**: National Palace Museum *Jiuchenggong Liquanming* Song Rubbing (Public Domain)
- **Build Scripts, Verification Tooling & Demo**: [MIT License](licenses/MIT.txt)
