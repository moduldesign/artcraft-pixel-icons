# ArtCraft Pixel Icons

Pixel-art app icons for the ArtCraft suite: seven animal mascots, each in a light and a dark version, as SVG and transparent PNG.

![All 14 icons](preview.png)

| App | Animal | Colour |
|---|---|---|
| PhotoCraft | Fox | `#6ea4fd` |
| VectorCraft | Dragon | `#a690fc` |
| DesignCraft | Cat | `#ea71d5` |
| FigCraft | Chameleon | `#40c154` |
| FilmCraft | Owl | `#fe7170` |
| EffectCraft | Unicorn | `#fe7a17` |
| PDFCraft | Lion | `#08b9c8` |

Light mode: black on colour. Dark mode: colour on black (`#111111`), with white accents.

## Files

```
svg/icon/    icon with its background tile, 22 × 22 pixel grid
svg/glyph/   the animal only, no background, 16 × 16 pixel grid
png/icon/    22, 220, 440 and 1100 px, transparent corners
png/glyph/   16, 160, 320 and 800 px, transparent background
```

The files are named `<app>-<light|dark>`, for example `svg/icon/photocraft-dark.svg`.

In the SVGs every pixel is an exact square on a whole-number grid, and the pixels of one colour share one path, so you can recolour them in a single step. The tile is a superellipse (squircle), not a rounded rectangle.

The PNG sizes are whole multiples of the grid, so the pixels stay sharp. To use another size, export it from the SVG. If the size is not a multiple of the grid (22 for icons, 16 for glyphs), the pixel edges will be blurred.

In the glyph files the background colour is transparent: in the light versions the coloured parts are missing, and in the dark versions the black parts are missing.

## License

© 2026 Modul Design Services

These icons are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). See [LICENSE](LICENSE) for the full text.

You may use, share and adapt them for any purpose, including commercial use, as long as you give credit. For example:

> ArtCraft Pixel Icons by Modul Design Services, licensed under CC BY 4.0

## Note

This is an unofficial icon proposal. The app names ArtCraft, PhotoCraft, VectorCraft, DesignCraft, FigCraft, FilmCraft, EffectCraft and PDFCraft belong to their respective owners. The license covers the artwork only, not those names.
