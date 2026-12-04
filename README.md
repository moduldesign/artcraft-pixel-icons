# Artcraft Pixel Icons

![preview](preview/preview.png)

A set of free pixel icons for the artcraft programs.
This icon set contains seven animal icons, each in a light and a dark version, as SVG and transparent PNG.

| App         | Animal    |
| ----------- | --------- |
| PhotoCraft  | Fox       |
| VectorCraft | Dragon    |
| DesignCraft | Cat       |
| FigCraft    | Chameleon |
| FilmCraft   | Owl       |
| EffectCraft | Unicorn   |
| PDFCraft    | Lion      |

Light mode: black on colour. Dark mode: colour on black (`#111111`), with white accents.

## Files

svg/icon/    icon with its background tile, 22 × 22 pixel grid
svg/glyph/   the animal only, no background, 16 × 16 pixel grid
png/icon/    22, 220, 440 and 1100 px, transparent corners
png/glyph/   16, 160, 320 and 800 px, transparent background

The files are named `<app>-<light|dark>`, for example `svg/icon/photocraft-dark.svg`.

## Recolouring

In the SVGs every pixel is an exact square on a whole-number grid, and the pixels of one colour share one path, so you can recolour them in a single step. The tile is a superellipse (squircle), not a rounded rectangle.

## Create your own size

The PNG sizes are whole multiples of the grid, so the pixels stay sharp. To use another size, export it from the SVG. If the size is not a multiple of the grid (22 for icons, 16 for glyphs), the pixel edges will be blurred.

## Glyph Files

In the glyph files the background colour is transparent: in the light versions the coloured parts are missing, and in the dark versions the black parts are missing.
