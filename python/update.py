import os
import sys
import shutil
import tomllib

from pathlib import Path
from subprocess import run

ROOT = Path(os.getcwd())

MODS: dict[Path, dict]  = {
    path: tomllib.loads(path.read_text(encoding='utf-8'))
    for path in (ROOT / "mods").glob("**/*.pw.toml")
}

def get_mod_path(name: str) -> Path:
    for modpath in MODS:
        if modpath.name.endswith(name + ".pw.toml"):
            return modpath

    return None

def update(mod: str):
    run(["packwiz", "update", mod, "-y"])

    modpath = get_mod_path(mod)

    if modpath != None:
        text = modpath.read_text(encoding='utf-8')
        modpath.write_text(text.replace('filename = "', 'filename = "../'), encoding='utf-8')

    run(["packwiz", "refresh"])

if __name__ == "__main__":
    mods = sys.argv[1:]

    for mod in mods:
        if len(mod) == 0:
            continue

        update(mod)
