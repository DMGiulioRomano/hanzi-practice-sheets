# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**Tianzi Grid Generator** — Generates multi-page PDF practice sheets for Chinese characters (田字格). Each row has: pinyin (col 0), reference character (col 1), practice cells with guide lines (col 2+). Characters are read from `caratteri.txt`.

## Setup & Running

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

python tianzi_grid.py
```

No test suite, linter, or build system.

## Architecture

All logic is in `tianzi_grid.py`. Two separate rendering paths exist:

- `create_tianzi_grid_with_chars()` — generates an SVG string (currently unused/commented out at the bottom)
- `create_tianzi_pdf()` — the active path, draws directly to PDF via ReportLab canvas

**PDF layout** is fully automatic: `cols` and `rows` per page are computed from `page_size`, `cell_size`, and `margin`. Characters are paginated in chunks of `rows`. Column layout is fixed: col 0 = pinyin (no guide lines), col 1 = reference character (with guide lines), col 2+ = practice cells.

**Font handling** uses two separate lookup functions:
- `find_cjk_font()` — for Chinese characters (prefers MKai PRC SemiBold)
- `find_pinyin_font()` — for pinyin Latin+diacritics (prefers Arial Unicode, which renders tone marks correctly; the CJK font has broken spacing for these)

`get_pinyin()` uses `pypinyin` to auto-generate pinyin from a character (first reading only).

## Configuration

Edit the `=== CONFIGURA QUI ===` section at the bottom of `tianzi_grid.py`:

- Characters: edit `caratteri.txt` (one character per line)
- Page size, cell size, colors, title/subtitle: pass as arguments to `create_tianzi_pdf()`

Key parameters of `create_tianzi_pdf()`:

| Parameter    | Default      | Notes                                          |
|--------------|--------------|------------------------------------------------|
| `page_size`  | `A4`         | Any `reportlab.lib.pagesizes` constant         |
| `cell_size`  | `1.5*cm`     | Drives cols/rows count automatically           |
| `char_scale` | `0.7`        | Character size as fraction of cell             |
| `dash_color` | `(0.7,0.7,0.7)` | RGB 0–1; controls guide line visibility     |
| `title`      | `"田字格練習"` | Rendered with the CJK font                    |
