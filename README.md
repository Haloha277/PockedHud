# POCKET HUD

Minimal Bedrock HUD add-on for Minecraft **1.26.30.x**.

## Features in this first build
- World day counter: `Days : N` (new worlds display day 1; it advances with the in-game world day).
- Player coordinates shown as separate X, Y and Z values.
- Compact action-bar display; no block highlighting, x-ray, or visibility cheats.
- Uses stable `@minecraft/server` 2.8.0, released for Bedrock 1.26.30.

## Install
Import the generated `.mcaddon` file, then activate **POCKET HUD BP** and **POCKET HUD RP** in the world. The Behavior Pack runs the script; the Resource Pack supplies the pack identity. No experimental APIs are used.

## Camera perspective
For the native camera perspective button on touch devices, enable **Show Camera Perspective Button** in Minecraft's Touch settings. It cycles the built-in perspectives; this add-on does not draw fake camera buttons.

## Build locally
Run `python tools/build.py`. It creates:
- `dist/POCKET-HUD-BP.mcpack`
- `dist/POCKET-HUD-RP.mcpack`
- `dist/POCKET-HUD.mcaddon`

GitHub Actions builds these files on every push to `main` and on manual dispatch. Download the artifact named `pocket-hud-build` from the workflow run.

## Compatibility
Target: Bedrock 1.26.30.x. The script uses the stable `@minecraft/server` 2.8.0 API. This repository's GitHub build validates JSON and packages the packs; an in-game test is still required to verify rendering on the target device/version.
