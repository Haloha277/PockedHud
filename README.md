# POCKET HUD

Minimal Bedrock HUD add-on for Minecraft **1.26.30.x**.

## Features in this build
- World day counter: `Days : N` (new worlds display day 1; it advances with the in-game world day).
- Player coordinates shown as separate X, Y and Z values.
- Compact action-bar display; no block highlighting, x-ray, or visibility cheats.
- Uses stable `@minecraft/server` 2.8.0, released for Bedrock 1.26.30.

## Android install (important for Bedrock 26.30)
Some Android builds have a Minecraft importer bug where tapping a pack while Minecraft is fully closed launches the game but silently does nothing. The tracked issue lists Bedrock 26.30 among affected versions.

Use this sequence:
1. Download the GitHub Actions artifact named `pocket-hud-build` and extract the outer ZIP once.
2. Launch Minecraft and wait until the main menu is fully loaded.
3. Press Home to put Minecraft in the background. **Do not force-stop it or swipe it away from Recent Apps.**
4. While Minecraft remains in the background, open your file manager and tap `POCKET-HUD.mcaddon`.
5. Return to Minecraft. Look for the import notifications, then check **Settings > Storage** if needed.
6. Activate **POCKET HUD BP** and **POCKET HUD RP** in the world settings.

If no import notification appears, repeat steps 2–4 promptly so Minecraft is still suspended in the background when the file is opened. This is a workaround for the game's importer, not a code-side fix.

## Individual packs
The artifact also includes `POCKET-HUD-BP.mcpack` and `POCKET-HUD-RP.mcpack`. Prefer the combined `.mcaddon` above so both packs are imported together.

## Camera perspective
For the native camera perspective button on touch devices, enable **Show Camera Perspective Button** in Minecraft's Touch settings. It cycles the built-in perspectives; this add-on does not draw fake camera buttons.

## Build locally
Run `python tools/build.py`. It creates and structurally verifies:
- `dist/POCKET-HUD-BP.mcpack`
- `dist/POCKET-HUD-RP.mcpack`
- `dist/POCKET-HUD.mcaddon`

GitHub Actions builds these files on every push to `main` and on manual dispatch. Download the artifact named `pocket-hud-build` from the workflow run.

## Compatibility
Target: Bedrock 1.26.30.x. The script uses stable `@minecraft/server` 2.8.0. CI validates JSON, root-level manifests, script paths, pack dependencies, and nested ZIP integrity. An in-game test is still required to verify behavior on the target device/version.
