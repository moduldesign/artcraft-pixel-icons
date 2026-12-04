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

It needs `curl` or `wget`. With ImageMagick (`magick`) it also installs PNGs in all sizes; without it only the SVGs, which most desktops show just as well.

Only apps that are installed are changed. The script uses the icon name from each app's `.desktop` file, for example `ai.storyteller.photocraft`. If an app uses another name, check it with `grep Icon= ~/.local/share/applications/*.desktop` and change it in the `APPS` list at the top of the script.

<details>
<summary>The whole script</summary>

```bash
#!/usr/bin/env bash
# ArtCraft Pixel Icons for Linux
# https://github.com/moduldesign/artcraft-pixel-icons  (CC0)
#
# Replaces the icons of the ArtCraft apps with the pixel icons and keeps
# them after app updates: a systemd watcher runs this script again whenever
# an update writes its own icons back.
#
#   artcraft-pixel-icons install         download icons (light mode), set up watcher
#   artcraft-pixel-icons install dark    the same with the dark mode icons
#   artcraft-pixel-icons restore         original icons back, watcher off
#   artcraft-pixel-icons                 apply again (the watcher does this)
#
# Needs: curl or wget. Optional: ImageMagick (magick) for the PNG sizes;
# without it only the SVGs are installed, which most desktops show as well.

set -euo pipefail

BASE_URL="https://raw.githubusercontent.com/moduldesign/artcraft-pixel-icons/main"
STORE="$HOME/.local/share/artcraft-pixel-icons"
ICONS="$HOME/.local/share/icons/hicolor"
BACKUP="$STORE/original-backup"
UNITS="$HOME/.config/systemd/user"
SIZES=(16 24 32 48 64 128 256 512)

# file name in the repo : icon name in the app's .desktop file (Icon=...)
# If an app uses another icon name, change it here.
APPS=(
    anicraft:ai.storyteller.anicraft
    artcraft-launcher:ai.storyteller.artcraft-launcher
    cadcraft:ai.storyteller.cadcraft
    craftanything:ai.storyteller.craftanything
    deckcraft:ai.storyteller.deckcraft
    designcraft:ai.storyteller.designcraft
    effectcraft:ai.storyteller.effectcraft
    figcraft:ai.storyteller.figcraft
    filmcraft:ai.storyteller.filmcraft
    gridcraft:ai.storyteller.gridcraft
    lightcraft:ai.storyteller.lightcraft
    mailcraft:ai.storyteller.mailcraft
    materialcraft:ai.storyteller.materialcraft
    pdfcraft:ai.storyteller.pdfcraft
    photocraft:ai.storyteller.photocraft
    solidcraft:io.tangencylabs.solidcraft
    soundcraft:ai.storyteller.soundcraft
    texturecraft:ai.storyteller.texturecraft
    vectorcraft:ai.storyteller.vectorcraft
    wordcraft:ai.storyteller.wordcraft
)

update_cache() {
    gtk-update-icon-cache -f -t -q "$ICONS" 2>/dev/null || true
    update-desktop-database -q "$HOME/.local/share/applications" 2>/dev/null || true
}

fetch() {  # fetch <repo path> <target file>
    if [[ -n "${ICON_SOURCE:-}" ]]; then   # local copy of the repo, for testing
        cp "$ICON_SOURCE/$1" "$2"
    elif command -v curl >/dev/null; then
        curl -fsSL "$BASE_URL/$1" -o "$2"
    else
        wget -q "$BASE_URL/$1" -O "$2"
    fi
}

install_icons() {
    local variant="${1:-light}" mode name id s
    [[ "$variant" == light || "$variant" == dark ]] || { echo "usage: $0 install [light|dark]" >&2; exit 1; }
    command -v curl >/dev/null || command -v wget >/dev/null || [[ -n "${ICON_SOURCE:-}" ]] \
        || { echo "Needs curl or wget." >&2; exit 1; }
    local magick=0
    command -v magick >/dev/null && magick=1
    (( magick )) || echo "magick not found: installing SVGs only."

    # Take our own icons (from the store as it is now) out of hicolor first,
    # so a changed icon is never mistaken for an original and backed up.
    remove_own_icons

    echo "Downloading icons ..."
    TMP="$(mktemp -d)"
    trap 'rm -rf "$TMP"' EXIT
    for mode in light dark; do
        mkdir -p "$TMP/$mode/scalable/apps"
        for entry in "${APPS[@]}"; do
            name="${entry%%:*}"; id="${entry##*:}"
            fetch "svg/${mode}mode/$name.svg" "$TMP/$mode/scalable/apps/$id.svg"
            (( magick )) || continue
            fetch "png/${mode}mode/$name.png" "$TMP/$name.png"
            for s in "${SIZES[@]}"; do
                mkdir -p "$TMP/$mode/${s}x${s}/apps"
                magick "$TMP/$name.png" -filter Box -resize "${s}x${s}" -strip \
                    -define png:exclude-chunks=date,time "$TMP/$mode/${s}x${s}/apps/$id.png"
            done
        done
        rm -rf "${STORE:?}/$mode"
        mkdir -p "$STORE"
        cp -r "$TMP/$mode" "$STORE/$mode"
    done

    # The script itself goes to ~/.local/bin, the watcher calls it from there.
    local self; self="$(readlink -f "$0")"
    mkdir -p "$HOME/.local/bin" "$UNITS"
    [[ "$self" == "$HOME/.local/bin/artcraft-pixel-icons" ]] \
        || install -m 755 "$self" "$HOME/.local/bin/artcraft-pixel-icons"

    cat > "$UNITS/artcraft-pixel-icons.service" <<UNIT
[Unit]
Description=Apply the ArtCraft pixel icons

[Service]
Type=oneshot
Environment=VARIANT=$variant
# wait a moment so a running update can finish writing
ExecStartPre=/usr/bin/sleep 3
ExecStart=%h/.local/bin/artcraft-pixel-icons
UNIT
    {
        printf '[Unit]\nDescription=Put the ArtCraft pixel icons back after app updates\n\n[Path]\n'
        printf 'PathChanged=%%h/.local/share/applications\n'
        printf 'PathChanged=%%h/.local/share/icons/hicolor\n'
        for s in 16x16 24x24 32x32 48x48 64x64 128x128 180x180 256x256 512x512 scalable; do
            printf 'PathChanged=%%h/.local/share/icons/hicolor/%s/apps\n' "$s"
        done
        printf '\n[Install]\nWantedBy=default.target\n'
    } > "$UNITS/artcraft-pixel-icons.path"

    systemctl --user daemon-reload
    systemctl --user enable --now artcraft-pixel-icons.path
    VARIANT="$variant" apply
    echo "Done ($variant). The icons now come back by themselves after app updates."
}

restore() {
    systemctl --user disable --now artcraft-pixel-icons.path 2>/dev/null || true
    for entry in "${APPS[@]}"; do
        rm -f "$ICONS"/*/apps/"${entry##*:}".{png,svg}
    done
    [[ -d "$BACKUP" ]] && cp -a "$BACKUP"/. "$ICONS"/
    update_cache
    echo "Original icons restored, watcher stopped."
}

remove_own_icons() {
    local entry f
    for entry in "${APPS[@]}"; do
        for f in "$ICONS"/*/apps/"${entry##*:}".{png,svg}; do
            [[ -e "$f" ]] && is_pixel_icon "$f" "${f#"$ICONS"/}" && rm -f "$f"
        done
    done
    return 0
}

is_pixel_icon() {  # is_pixel_icon <file> <path relative to hicolor>
    local v
    for v in light dark; do
        cmp -s "$1" "$STORE/$v/$2" && return 0
    done
    return 1
}

apply() {
    local variant="${VARIANT:-light}" src id f rel new dst changed=0
    src="$STORE/$variant"
    [[ -d "$src" ]] || { echo "No icons in $src, run: $0 install" >&2; exit 1; }

    for entry in "${APPS[@]}"; do
        id="${entry##*:}"
        # Only touch apps that are installed (have icons of their own).
        compgen -G "$ICONS/*/apps/$id.*" >/dev/null || continue

        for f in "$ICONS"/*/apps/"$id".{png,svg}; do
            [[ -e "$f" ]] || continue
            rel="${f#"$ICONS"/}"
            # Back up the original once, before anything is overwritten.
            # Never back up a pixel icon (light or dark) as an original.
            if [[ ! -e "$BACKUP/$rel" ]] && ! is_pixel_icon "$f" "$rel"; then
                mkdir -p "$BACKUP/$(dirname "$rel")"
                cp -a "$f" "$BACKUP/$rel"
            fi
            # Sizes an update creates that are not in the store
            # (e.g. 180x180): delete, so no old icon slips through.
            if [[ ! -e "$src/$rel" ]]; then
                rm -f "$f"; changed=1
            fi
        done

        # Copy the pixel icons in all sizes, only if they differ.
        while IFS= read -r -d '' new; do
            rel="${new#"$src"/}"
            dst="$ICONS/$rel"
            if ! cmp -s "$new" "$dst"; then
                mkdir -p "$(dirname "$dst")"
                cp "$new" "$dst"; changed=1
            fi
        done < <(find "$src" -type f -name "$id.*" -print0)
    done

    if (( changed )); then
        update_cache
        echo "Pixel icons ($variant) applied."
    fi
}

case "${1:-}" in
    install) install_icons "${2:-light}" ;;
    restore) restore ;;
    "")      apply ;;
    *)       sed -n '2,15p' "$0" | sed 's/^# \{0,1\}//'; exit 1 ;;
esac
```

</details>

## MacOS

**Quick way.** Open the PNG in Preview, choose *Edit → Select All* and *Edit → Copy*. In Finder, select the app in *Applications*, press `⌘ I`, click the small icon at the top left of the info window and press `⌘ V`. Then run `killall Dock` in Terminal if the Dock still shows the old icon.

**Keep the icon after updates.** An update replaces the whole app, and with it the custom icon. To set the icons again on every update, use [fileicon](https://github.com/mklement0/fileicon) and a launchd agent that watches the *Applications* folder.

1. Install fileicon: `brew install fileicon`
2. Save this as `~/bin/artcraft-pixel-icons` and make it runnable with `chmod +x ~/bin/artcraft-pixel-icons`. Set `ICONS` to the folder of this repo and check the app names in *Applications*:

   ```sh
   #!/bin/sh
   ICONS="$HOME/artcraft-pixel-icons/png/lightmode"   # or darkmode
   for pair in "PhotoCraft:photocraft" "VectorCraft:vectorcraft" \
               "DesignCraft:designcraft" "FigCraft:figcraft"; do   # add more apps
       app="/Applications/${pair%%:*}.app"; icon="$ICONS/${pair##*:}.png"
       [ -d "$app" ] || continue
       /opt/homebrew/bin/fileicon test "$app" >/dev/null || /opt/homebrew/bin/fileicon set "$app" "$icon"
   done
   ```

   On Intel Macs fileicon is in `/usr/local/bin` instead of `/opt/homebrew/bin`.

3. Save this as `~/Library/LaunchAgents/artcraft-pixel-icons.plist`, with your user name in place of `YOU`:

   ```xml
   <?xml version="1.0" encoding="UTF-8"?>
   <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
   <plist version="1.0">
   <dict>
       <key>Label</key>             <string>artcraft-pixel-icons</string>
       <key>ProgramArguments</key>  <array><string>/Users/YOU/bin/artcraft-pixel-icons</string></array>
       <key>WatchPaths</key>        <array><string>/Applications</string></array>
       <key>RunAtLoad</key>         <true/>
   </dict>
   </plist>
   ```

4. Start it: `launchctl load ~/Library/LaunchAgents/artcraft-pixel-icons.plist`

If macOS asks, allow the agent to change apps under *System Settings → Privacy & Security → App Management*. To undo, unload the agent with `launchctl unload …` and remove the icons with `fileicon rm /Applications/<App>.app`.

## Recolouring

In the SVGs every pixel is an exact square on a whole-number grid, and the pixels of one colour share one path, so you can recolour them in a single step. The tile is a superellipse (squircle), not a rounded rectangle.

## Editing and building

Each icon is drawn as text in `source/<app>.txt`, 22 × 22 characters: `#` black, `o` white, `.` tile colour. The colours are in `build.py`. After a change, build all SVGs, PNGs and the preview again with:

```sh
python3 build.py      # needs Pillow and the Inter font
```

To make PNGs in another size, export them from the SVG. If the size is not a multiple of 22, the pixel edges will be blurred.
