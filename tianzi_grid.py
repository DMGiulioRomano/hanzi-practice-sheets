# -*- coding: utf-8 -*-
import os
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4, A5, A6
from reportlab.lib.units import cm
from pypinyin import pinyin, Style


def get_pinyin(char):
    """Restituisce il pinyin del carattere (prima lettura disponibile)."""
    readings = pinyin(char, style=Style.TONE)
    if not readings:
        return ""
    return readings[0][0]

def create_tianzi_grid_with_chars(
    cell_size=100, cols=10, rows=10, margin=20,
    line_color="#333333", dash_color="#C3C0C0",
    stroke_width=1.5, dash_width=0.8, characters=None
):
    width = margin * 2 + cell_size * cols
    height = margin * 2 + cell_size * rows

    if characters is None:
        characters = []

    svg_lines = []
    svg_lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">')
    svg_lines.append(f'  <rect width="100%" height="100%" fill="white"/>')
    svg_lines.append(f'  <defs>')
    svg_lines.append(f'    <style>')
    svg_lines.append(f'      .main-line {{ stroke: {line_color}; stroke-width: {stroke_width}; fill: none; }}')
    svg_lines.append(f'      .dash-line {{ stroke: {dash_color}; stroke-width: {dash_width}; stroke-dasharray: 4,4; fill: none; }}')
    svg_lines.append(f'      .char-text {{ font-family: "KaiTi", "STKaiti", "SimSun", serif; font-size: {cell_size * 0.6}px; fill: #000; text-anchor: middle; dominant-baseline: central; }}')
    svg_lines.append(f'    </style>')
    svg_lines.append(f'  </defs>')

    for row in range(rows):
        for col in range(cols):
            x = margin + col * cell_size
            y = margin + row * cell_size
            cx = x + cell_size / 2
            cy = y + cell_size / 2

            svg_lines.append(f'  <rect x="{x}" y="{y}" width="{cell_size}" height="{cell_size}" class="main-line"/>')
            svg_lines.append(f'  <line x1="{x}" y1="{cy}" x2="{x + cell_size}" y2="{cy}" class="dash-line"/>')
            svg_lines.append(f'  <line x1="{cx}" y1="{y}" x2="{cx}" y2="{y + cell_size}" class="dash-line"/>')
            svg_lines.append(f'  <line x1="{x}" y1="{y}" x2="{x + cell_size}" y2="{y + cell_size}" class="dash-line"/>')
            svg_lines.append(f'  <line x1="{x + cell_size}" y1="{y}" x2="{x}" y2="{y + cell_size}" class="dash-line"/>')

            if col == 0 and row < len(characters):
                svg_lines.append(f'  <text x="{cx}" y="{cy}" class="char-text">{characters[row]}</text>')

    svg_lines.append('</svg>')
    return ''.join(svg_lines)


def find_cjk_font():
    candidates = [
        "/Library/Fonts/MKai PRC SemiBold.woff.ttf",
        "/System/Library/Fonts/Supplemental/Songti.ttc",
        "/Library/Fonts/Songti.ttc",
        "/System/Library/Fonts/STHeiti Medium.ttc",
        "/System/Library/Fonts/PingFang.ttc",
        "/Library/Fonts/Arial Unicode.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            return path
    return None


def find_pinyin_font():
    candidates = [
        "/Library/Fonts/Arial Unicode.ttf",
        "/System/Library/Fonts/Supplemental/Arial Unicode.ttf",
        "/System/Library/Fonts/Supplemental/Songti.ttc",
        "/Library/Fonts/MKai PRC SemiBold.woff.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            return path
    return None


def create_tianzi_pdf(
    pdf_path, characters, page_size=A4, cell_size=1.5*cm,
    margin=1.0*cm, char_scale=0.7,
    title="田字格練習", subtitle="Nome: _______________________  Data: ___________",
    line_color=(0.2, 0.2, 0.2), dash_color=(0.7, 0.7, 0.7),
    stroke_width=1.5, dash_width=0.8
):
    font_path = find_cjk_font()
    if font_path:
        pdfmetrics.registerFont(TTFont("CJKFont", font_path, subfontIndex=0))
        font_name = "CJKFont"
    else:
        print("⚠️  Nessun font CJK trovato nel sistema. I caratteri potrebbero non essere visibili.")
        font_name = "Helvetica"

    pinyin_path = find_pinyin_font()
    if pinyin_path:
        pdfmetrics.registerFont(TTFont("PinyinFont", pinyin_path, subfontIndex=0))
        pinyin_font = "PinyinFont"
    else:
        pinyin_font = font_name

    page_w, page_h = page_size
    header_h = 1.8 * cm

    # 2 colonne fisse (pinyin + carattere) + celle di pratica
    practice_cols = int((page_w - 2 * margin) / cell_size) - 2
    rows = int((page_h - header_h - 2 * margin) / cell_size)
    total_cols = practice_cols + 2

    grid_w = cell_size * total_cols
    grid_h = cell_size * rows

    offset_x = (page_w - grid_w) / 2
    offset_y = (page_h - header_h - grid_h) / 2

    c = canvas.Canvas(pdf_path, pagesize=page_size)

    # Suddividi i caratteri in pagine da `rows` caratteri ciascuna
    pages = [characters[i:i + rows] for i in range(0, max(len(characters), 1), rows)]

    for page_num, page_chars in enumerate(pages):
        # --- Intestazione ---
        header_top = page_h - 0.6 * cm
        c.setFillColorRGB(0, 0, 0)
        c.setFont(font_name, 14)
        c.drawCentredString(page_w / 2, header_top - 14, title)
        c.setFont("Helvetica", 9)
        c.drawCentredString(page_w / 2, header_top - 14 - 16, subtitle)

        # --- Griglia ---
        for row in range(rows):
            for col in range(total_cols):
                x = offset_x + col * cell_size
                y_top = offset_y + grid_h - row * cell_size
                y_bottom = y_top - cell_size
                cx = x + cell_size / 2
                cy = (y_top + y_bottom) / 2

                # Bordo cella
                c.setStrokeColorRGB(*line_color)
                c.setLineWidth(stroke_width)
                c.rect(x, y_bottom, cell_size, cell_size, fill=0)

                # Linee guida tratteggiate in tutte le celle tranne il pinyin (col >= 1)
                if col >= 1:
                    c.setStrokeColorRGB(*dash_color)
                    c.setLineWidth(dash_width)
                    c.setDash(4, 4)
                    c.line(x, cy, x + cell_size, cy)
                    c.line(cx, y_bottom, cx, y_top)
                    c.line(x, y_top, x + cell_size, y_bottom)
                    c.line(x + cell_size, y_top, x, y_bottom)
                    c.setDash()

                if row < len(page_chars):
                    c.setFillColorRGB(0, 0, 0)

                    # Col 0: pinyin
                    if col == 0:
                        py = get_pinyin(page_chars[row])
                        font_size = min(cell_size * 0.28, 10)
                        c.setFont(pinyin_font, font_size)
                        c.drawCentredString(cx, cy - font_size * 0.3, py)

                    # Col 1: carattere di riferimento
                    elif col == 1:
                        c.setFont(font_name, cell_size * char_scale)
                        c.drawCentredString(cx, cy - cell_size * 0.22, page_chars[row])

        if page_num < len(pages) - 1:
            c.showPage()

    c.save()


# === CONFIGURA QUI ===
with open("caratteri.txt", encoding="utf-8") as f:
    chars = [line.strip() for line in f if line.strip()]
svg_path = "tianzi_grid.svg"
pdf_path = "tianzi_grid.pdf"

# Genera SVG
#vg_content = create_tianzi_grid_with_chars(cols=12, rows=12, cell_size=100, characters=chars)
#with open(svg_path, "w", encoding="utf-8") as f:
#    f.write(svg_content)

# Genera PDF direttamente con ReportLab + font CJK
print("📄 Generazione PDF...")
create_tianzi_pdf(pdf_path, chars, page_size=A5)

print(f"✅ SVG: {svg_path}")
#print(f"✅ PDF: {pdf_path}")
print(f"📝 Caratteri: {chars}")
