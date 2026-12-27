#!/usr/bin/env python3
"""Build and structurally verify POCKET HUD Bedrock packs."""
from pathlib import Path
import json
import shutil
import zipfile
from io import BytesIO

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
BP = ROOT / "behavior_packs" / "pocket_hud_bp"
RP = ROOT / "resource_packs" / "pocket_hud_rp"


def read_manifest(pack_dir: Path) -> dict:
    manifest_path = pack_dir / "manifest.json"
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    if data.get("format_version") != 2:
        raise ValueError(f"Unsupported manifest format: {manifest_path}")
    if not data.get("header", {}).get("uuid"):
        raise ValueError(f"Missing header UUID: {manifest_path}")
    if not data.get("modules"):
        raise ValueError(f"Missing modules: {manifest_path}")
    for module in data["modules"]:
        if not module.get("uuid") or not module.get("version"):
            raise ValueError(f"Module UUID/version missing: {manifest_path}")
        if module.get("type") == "script":
            entry = pack_dir / module["entry"]
            if not entry.is_file():
                raise FileNotFoundError(f"Missing script entry: {entry}")
    return data


def write_mcpack(source: Path, output: Path) -> None:
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(source.rglob("*")):
            if path.is_file():
                archive.write(path, path.relative_to(source).as_posix())


def verify_mcpack(path: Path) -> dict:
    with zipfile.ZipFile(path, "r") as archive:
        if archive.testzip() is not None:
            raise ValueError(f"Corrupt ZIP member in {path}")
        names = archive.namelist()
        if "manifest.json" not in names:
            raise ValueError(f"manifest.json is not at archive root: {path}")
        manifest = json.loads(archive.read("manifest.json").decode("utf-8"))
        for module in manifest.get("modules", []):
            if module.get("type") == "script":
                entry = module.get("entry", "")
                if entry not in names:
                    raise ValueError(f"Script entry {entry!r} missing from {path}")
        return manifest


def main() -> None:
    bp_manifest = read_manifest(BP)
    rp_manifest = read_manifest(RP)

    ui_file = RP / "ui" / "hud_screen.json"
    ui_data = json.loads(ui_file.read_text(encoding="utf-8"))
    if ui_data.get("namespace") != "hud":
        raise ValueError("HUD UI file must extend the vanilla hud namespace")
    if "root_panel" not in ui_data:
        raise ValueError("HUD UI file does not modify root_panel")
    ui_text = ui_file.read_text(encoding="utf-8")
    for required in ("pocket_hud_toggle", "pocket_hud_panel", "#player_position_text", "#number_of_days_played_text"):
        if required not in ui_text:
            raise ValueError(f"Required HUD UI feature missing: {required}")

    rp_uuid = rp_manifest["header"]["uuid"]
    dependencies = bp_manifest.get("dependencies", [])
    if not any(d.get("uuid") == rp_uuid for d in dependencies):
        raise ValueError("Behavior pack does not depend on the companion resource pack")
    dependency = next(d for d in dependencies if d.get("uuid") == rp_uuid)
    if dependency.get("version") != rp_manifest["header"]["version"]:
        raise ValueError("Behavior/resource pack dependency version mismatch")

    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)

    bp_file = DIST / "POCKET-HUD-BP.mcpack"
    rp_file = DIST / "POCKET-HUD-RP.mcpack"
    addon_file = DIST / "POCKET-HUD.mcaddon"

    write_mcpack(BP, bp_file)
    write_mcpack(RP, rp_file)
    verify_mcpack(bp_file)
    verify_mcpack(rp_file)

    with zipfile.ZipFile(addon_file, "w", zipfile.ZIP_DEFLATED) as addon:
        addon.write(bp_file, bp_file.name)
        addon.write(rp_file, rp_file.name)

    with zipfile.ZipFile(addon_file, "r") as addon:
        if addon.testzip() is not None:
            raise ValueError("Corrupt .mcaddon archive")
        nested = addon.namelist()
        if set(nested) != {bp_file.name, rp_file.name}:
            raise ValueError(f"Unexpected .mcaddon contents: {nested}")
        for member in nested:
            with zipfile.ZipFile(BytesIO(addon.read(member)), "r") as pack:
                if "manifest.json" not in pack.namelist():
                    raise ValueError(f"Nested pack has no root manifest: {member}")
                json.loads(pack.read("manifest.json").decode("utf-8"))

    for artifact in (bp_file, rp_file, addon_file):
        print(f"Verified {artifact.relative_to(ROOT)} ({artifact.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
