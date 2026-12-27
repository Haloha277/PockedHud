#!/usr/bin/env python3
"""Build POCKET HUD Bedrock packs using only the Python standard library."""
from pathlib import Path
import json
import shutil
import zipfile

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
BP = ROOT / "behavior_packs" / "pocket_hud_bp"
RP = ROOT / "resource_packs" / "pocket_hud_rp"


def validate_pack(pack_dir: Path) -> None:
    manifest_path = pack_dir / "manifest.json"
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    if data.get("format_version") != 2:
        raise ValueError(f"Unsupported manifest format: {manifest_path}")
    for module in data.get("modules", []):
        if module.get("type") == "script":
            entry = pack_dir / module["entry"]
            if not entry.is_file():
                raise FileNotFoundError(f"Missing script entry: {entry}")


def write_mcpack(source: Path, output: Path) -> None:
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(source.rglob("*")):
            if path.is_file():
                archive.write(path, path.relative_to(source).as_posix())


def main() -> None:
    validate_pack(BP)
    validate_pack(RP)
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)
    bp_file = DIST / "POCKET-HUD-BP.mcpack"
    rp_file = DIST / "POCKET-HUD-RP.mcpack"
    addon_file = DIST / "POCKET-HUD.mcaddon"
    write_mcpack(BP, bp_file)
    write_mcpack(RP, rp_file)
    with zipfile.ZipFile(addon_file, "w", zipfile.ZIP_DEFLATED) as addon:
        addon.write(bp_file, bp_file.name)
        addon.write(rp_file, rp_file.name)
    for artifact in (bp_file, rp_file, addon_file):
        print(f"Created {artifact.relative_to(ROOT)} ({artifact.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
