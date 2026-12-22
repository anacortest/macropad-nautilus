"""Build the portable profile using only the Python standard library."""
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parent


def build():
    meta = json.loads((ROOT / "manifest.json").read_text())
    data = json.loads((ROOT / "profile.json").read_text())
    rules = [dict(root_panel=meta["root"], **rule) for rule in meta["applications"]]
    if rules != data["window_rules"] or meta["root"] not in data["panels"]:
        raise ValueError("Check application identifiers and profile root")
    output = ROOT / "nautilus.macrodeck"
    with ZipFile(output, "w") as archive:
        for name in ("manifest.json", "profile.json", "README.md", "LICENSE"):
            archive.writestr(ZipInfo(name), (ROOT / name).read_bytes(), ZIP_DEFLATED)
    return output


if __name__ == "__main__":
    print(build())
