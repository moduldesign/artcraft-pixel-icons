# Artcraft Pixel Icons

![preview](preview/preview.png)

## Contents

- [About](#about)
- [Icons](#icons)
- [Files](#files)
- [Linux](#linux)
- [MacOS](#macos)
- [Recolouring](#recolouring)
- [Editing and building](#editing-and-building)

## About

A set of free pixel icons for the artcraft programs.
This icon set contains 20 icons, each in a light mode and a dark mode version, as SVG and transparent PNG.

Light mode: black on colour. Dark mode: colour on black (`#111111`), with white accents.

## Icons

| App               | Icon          | Colour    |
| ----------------- | ------------- | --------- |
| AniCraft          | Rabbit        | `#f2e641` |
| ArtCraft Launcher | A             | `#e9e9e9` |
| CADCraft          | Set square    | `#7ee3ea` |
| Craft Anything    | Raven         | `#6a6cf2` |
| DeckCraft         | Computer      | `#ff7a1f` |
| DesignCraft       | Cat           | `#b3e65a` |
| EffectCraft       | Unicorn       | `#f574c8` |
| FigCraft          | Chameleon     | `#43d16b` |
| FilmCraft         | Owl           | `#ad74f5` |
| GridCraft         | Table         | `#2fa36b` |
| LightCraft        | Lynx          | `#ffcb2e` |
| MailCraft         | Envelope      | `#4a95ff` |
| MaterialCraft     | Rhino         | `#2ccdb0` |
| PDFCraft          | Lion          | `#ff5a5a` |
| PhotoCraft        | Fox           | `#22acd0` |
| SolidCraft        | Cube          | `#93a3ff` |
| SoundCraft        | Bird          | `#86c9ff` |
| TextureCraft      | Zebra         | `#ffbe7d` |
| VectorCraft       | Dragon        | `#ff9f3d` |
| WordCraft         | Page and pen  | `#4a78e8` |

## Files

```
svg/lightmode/   icon with its background tile, 22 × 22 pixel grid
svg/darkmode/
png/lightmode/   1024 × 1024 px, transparent corners
png/darkmode/
```

The files are named after the app, for example `svg/darkmode/photocraft.svg`.

The PNGs are 1024 × 1024 px, the size macOS, Windows and Linux all use for their largest app icon, and every system scales it down well. 1024 is not a multiple of 22, so each pixel is 46 px wide (1012 px) with a 6 px transparent margin around it, which keeps all pixel edges sharp.

## Linux

Most Linux desktops take app icons from `~/.local/share/icons/hicolor`. You can copy the icons there yourself, but every app update writes its own icons back. The script [`linux/artcraft-pixel-icons`](linux/artcraft-pixel-icons) fixes that: it downloads the icons, copies them over the app icons in all sizes, keeps a backup of the originals and sets up a systemd watcher. When an update changes the icons, the watcher runs the script again, so the pixel icons come back by themselves.

Install in one go:

```sh
mkdir -p ~/.local/bin
curl -fsSL https://raw.githubusercontent.com/moduldesign/artcraft-pixel-icons/main/linux/artcraft-pixel-icons -o ~/.local/bin/artcraft-pixel-icons
chmod +x ~/.local/bin/artcraft-pixel-icons
~/.local/bin/artcraft-pixel-icons install        # light mode
~/.local/bin/artcraft-pixel-icons install dark   # or dark mode
```

Or copy the script below into a file, make it runnable with `chmod +x` and run it with `install`.

| Command                               | What it does                                    |
| ------------------------------------- | ----------------------------------------------- |
| `artcraft-pixel-icons install`        | download the icons (light mode), start watcher  |
| `artcraft-pixel-icons install dark`   | the same with the dark mode icons               |
| `artcraft-pixel-icons restore`        | original icons back, watcher off                |

## MacOS

Open the PNG in Preview, choose *Edit → Select All* and *Edit → Copy*. In Finder, select the app in *Applications*, press `⌘ I`, click the small icon at the top left of the info window and press `⌘ V`. Then run `killall Dock` in Terminal if the Dock still shows the old icon.

To make PNGs in another size, export them from the SVG. If the size is not a multiple of 22, the pixel edges will be blurred.
