# POCKET HUD

Custom Minecraft Bedrock HUD add-on targeting **1.26.30.x**.

## Features in v1.0.2
- Resource Pack renders the actual HUD interface through Bedrock JSON UI.
- A small **⋯** toggle button is added to the top-right of the gameplay HUD.
- Tapping the toggle opens/closes a compact POCKET HUD panel.
- The panel reads Minecraft's live built-in bindings for the world-day counter and player coordinates.
- The old Behavior Pack action-bar text was removed to avoid duplicate HUD output.

## Installation
1. Import `POCKET-HUD.mcaddon`.
2. Open the target world's settings.
3. Activate **POCKET HUD RP** under Resource Packs.
4. The Behavior Pack companion can also be activated; it no longer draws the HUD itself.
5. Enter the world and tap the **⋯** button near the top-right to open the panel.

## Android importer workaround
Some Android builds have a Minecraft importer bug where tapping a pack while Minecraft is fully closed launches the game but silently does nothing. The tracked issue lists Bedrock 26.30 among affected versions.

1. Launch Minecraft and wait until the main menu is fully loaded.
2. Press Home to put Minecraft in the background. Do not force-stop it or swipe it away from Recent Apps.
3. While Minecraft remains in the background, open your file manager and tap `POCKET-HUD.mcaddon`.
4. Return to Minecraft and check the import notification and **Settings > Storage**.

This is a workaround for the game's importer, not a code-side fix.

## Build locally
Run `python tools/build.py`. It creates:
- `dist/POCKET-HUD-BP.mcpack`
- `dist/POCKET-HUD-RP.mcpack`
- `dist/POCKET-HUD.mcaddon`

GitHub Actions builds these files on every push to `main` and on manual dispatch. The artifact is named `pocket-hud-build`.

## Compatibility notes
The interface uses Bedrock JSON UI to add controls to the gameplay HUD. JSON UI is currently documented but deprecated in favor of Ore UI, so future Minecraft updates may change or remove compatibility. CI validates JSON, manifests, pack dependencies, and ZIP structure. A real in-game test on Bedrock 1.26.30.5 is still required; CI cannot prove the button renders or responds correctly on-device.
