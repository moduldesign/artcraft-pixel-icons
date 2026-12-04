#!/usr/bin/env python3
"""Baut alle Icons aus den Pixel-Rastern in source/.

source/<app>.txt  22 x 22 Zeichen:  '#' schwarz, 'o' weiß, '.' Kachelfarbe
source/tile.path  Umriss der Kachel (Superellipse, n = 5)

Ausgabe:
  svg/lightmode/<app>.svg   svg/darkmode/<app>.svg
  png/lightmode/<app>.png   png/darkmode/<app>.png   (1024 x 1024)
  preview/preview.png

Lightmode: Schwarz auf Farbe.  Darkmode: Farbe auf Schwarz, Weiß bleibt Weiß.
Aufruf:  python3 build.py          (braucht Pillow)
"""
from pathlib import Path
import math
import subprocess
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).parent
GRID = 22
BLACK, WHITE = "#111111", "#ffffff"

NAMES = {
    "pdfcraft": "PDFCraft", "deckcraft": "DeckCraft", "vectorcraft": "VectorCraft",
    "texturecraft": "TextureCraft", "lightcraft": "LightCraft", "anicraft": "AniCraft",
    "designcraft": "DesignCraft", "figcraft": "FigCraft", "gridcraft": "GridCraft",
    "materialcraft": "MaterialCraft", "cadcraft": "CADCraft", "photocraft": "PhotoCraft",
    "soundcraft": "SoundCraft", "mailcraft": "MailCraft", "wordcraft": "WordCraft",
    "solidcraft": "SolidCraft", "craftanything": "Craft Anything", "filmcraft": "FilmCraft",
    "effectcraft": "EffectCraft", "artcraft-launcher": "ArtCraft Launcher",
}

PALETTE = {
    "pdfcraft":          "#ff5a5a",
    "deckcraft":         "#ff7a1f",
    "vectorcraft":       "#ff9f3d",
    "texturecraft":      "#ffbe7d",
    "lightcraft":        "#ffcb2e",
    "anicraft":          "#f2e641",
    "designcraft":       "#b3e65a",
    "figcraft":          "#43d16b",
    "gridcraft":         "#2fa36b",
    "materialcraft":     "#2ccdb0",
    "cadcraft":          "#7ee3ea",
    "photocraft":        "#22acd0",
    "soundcraft":        "#86c9ff",
    "mailcraft":         "#4a95ff",
    "wordcraft":         "#4a78e8",
    "solidcraft":        "#93a3ff",
    "craftanything":     "#6a6cf2",
    "filmcraft":         "#ad74f5",
    "effectcraft":       "#f574c8",
    "artcraft-launcher": "#e9e9e9",
}

# PNG: 1024 px (Standardgröße für macOS, Windows und Linux).
# 1024 ist kein Vielfaches von 22, darum 46 px pro Pixel (= 1012 px)
# und 6 px transparenter Rand, so bleiben alle Kanten scharf.
PNG_SIZE, CELL = 1024, 46
PAD = (PNG_SIZE - GRID * CELL) // 2
SS = 4  # Supersampling für die runde Kachelkante


def load(app):
    rows = (ROOT / "source" / f"{app}.txt").read_text().split("\n")[:GRID]
    assert len(rows) == GRID and all(len(r) == GRID for r in rows), app
    return rows


def runs(rows, ch):
    out = []
    for y, row in enumerate(rows):
        x = 0
        while x < GRID:
            if row[x] == ch:
                s = x
                while x < GRID and row[x] == ch:
                    x += 1
                out.append((s, y, x - s))
            else:
                x += 1
    return out


def colours(app, mode):
    c = PALETTE[app]
    # tile, '#', 'o'
    return (c, BLACK, WHITE) if mode == "lightmode" else (BLACK, c, WHITE)


def svg(app, rows, mode, tile_path):
    tile, dark, light = colours(app, mode)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {GRID} {GRID}" width="352" height="352">',
             f'<path fill="{tile}" d="{tile_path}"/>']
    for ch, fill in (("o", light), ("#", dark)):
        d = "".join(f"M{x} {y}h{w}v1h-{w}z" for x, y, w in runs(rows, ch))
        if d:
            parts.append(f'<path fill="{fill}" shape-rendering="crispEdges" d="{d}"/>')
    return "\n".join(parts) + "\n</svg>\n"


def superellipse_mask(size):
    big = size * SS
    m = Image.new("L", (big, big), 0)
    pts, r, n = [], big / 2, 5
    for i in range(2000):
        t = 2 * math.pi * i / 2000
        c, s = math.cos(t), math.sin(t)
        pts.append((r + r * (abs(c) ** (2 / n)) * (1 if c >= 0 else -1),
                    r + r * (abs(s) ** (2 / n)) * (1 if s >= 0 else -1)))
    ImageDraw.Draw(m).polygon(pts, fill=255)
    return m.reduce(SS)


def tile_image(app, rows, mode, mask, cell):
    tile, dark, light = colours(app, mode)
    side = GRID * cell
    img = Image.new("RGBA", (side, side), tile)
    d = ImageDraw.Draw(img)
    for ch, fill in (("o", light), ("#", dark)):
        for x, y, w in runs(rows, ch):
            d.rectangle([x * cell, y * cell, (x + w) * cell - 1, (y + 1) * cell - 1], fill=fill)
    img.putalpha(mask)
    return img


def png(app, rows, mode, mask):
    img = tile_image(app, rows, mode, mask, CELL)
    out = Image.new("RGBA", (PNG_SIZE, PNG_SIZE), (0, 0, 0, 0))
    out.paste(img, (PAD, PAD))
    return out


def font(size):
    """Inter (Medium) für die Namen in der Vorschau."""
    for name in ("Inter Variable", "Inter"):
        path = subprocess.run(["fc-match", "-f", "%{file}", name],
                              capture_output=True, text=True).stdout.strip()
        if "inter" not in Path(path).name.lower():
            continue
        f = ImageFont.truetype(path, size)
        try:
            f.set_variation_by_name("Medium")
        except Exception:
            pass
        return f
    raise SystemExit("Schrift Inter nicht gefunden (https://rsms.me/inter/).")


def preview(all_rows):
    """preview/preview.png: oben Lightmode, unten Darkmode, Name unter jedem Icon."""
    cell, cols, gap, label = 7, 10, 40, 44
    icon = GRID * cell                     # 154 px, ganzzahlig skaliert
    mask = superellipse_mask(icon)
    apps = list(PALETTE)
    rows_per_mode = -(-len(apps) // cols)
    colw, rowh = icon + gap, icon + label + gap // 2
    width = cols * colw + gap
    band = rows_per_mode * rowh + gap
    img = Image.new("RGB", (width, 2 * band), "#f4f4f4")
    d = ImageDraw.Draw(img)
    d.rectangle([0, band, width, 2 * band], fill="#262626")
    f = font(17)
    for m, (mode, text) in enumerate((("lightmode", "#111111"), ("darkmode", "#f4f4f4"))):
        for i, app in enumerate(apps):
            x = gap + (i % cols) * colw
            y = m * band + gap + (i // cols) * rowh
            img.paste(tile_image(app, all_rows[app], mode, mask, cell), (x, y),
                      tile_image(app, all_rows[app], mode, mask, cell))
            d.text((x + icon / 2, y + icon + 14), NAMES[app], fill=text, font=f, anchor="mt")
    (ROOT / "preview").mkdir(exist_ok=True)
    img.save(ROOT / "preview" / "preview.png", optimize=True)


def main():
    tile_path = (ROOT / "source" / "tile.path").read_text().strip()
    mask = superellipse_mask(GRID * CELL)
    for mode in ("lightmode", "darkmode"):
        (ROOT / "svg" / mode).mkdir(parents=True, exist_ok=True)
        (ROOT / "png" / mode).mkdir(parents=True, exist_ok=True)
    all_rows = {}
    for app in PALETTE:
        rows = all_rows[app] = load(app)
        for mode in ("lightmode", "darkmode"):
            (ROOT / "svg" / mode / f"{app}.svg").write_text(svg(app, rows, mode, tile_path))
            png(app, rows, mode, mask).save(ROOT / "png" / mode / f"{app}.png", optimize=True)
    preview(all_rows)
    print(f"{len(PALETTE)} Icons und Vorschau gebaut.")


if __name__ == "__main__":
    main()
