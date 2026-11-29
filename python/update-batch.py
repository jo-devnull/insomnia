import os
import re
import tomllib

from pathlib import Path
from subprocess import run

MODS = {}
ROOT = Path(os.getcwd())
PATTERN = re.compile(r"^(?!\+ )(?P<name>.+): (?P<file_path>.+) ->")
UPDATE_FILE = ROOT / "update.txt"
UPDATE_QUEUE = UPDATE_FILE.read_text(encoding='utf-8').splitlines()

for path in (ROOT / "mods").glob("**/*.pw.toml"):
    modinfo = tomllib.loads(path.read_text(encoding='utf-8'))
    MODS[modinfo["filename"]] = path

count = 0

for i in range(len(UPDATE_QUEUE)):
    line = UPDATE_QUEUE[i]
    mat = PATTERN.search(line)

    if line.startswith("+") or line == "":
        continue

    if mat == None:
        UPDATE_QUEUE[i] = ""
        continue

    file_path = mat.group("file_path")

    if not file_path in MODS:
        UPDATE_QUEUE[i] = ""
        continue

    target: Path = MODS[file_path].name.removesuffix(".pw.toml")

    run(["packwiz", "update", target, "-y"])
    text = MODS[file_path].read_text(encoding='utf-8')
    MODS[file_path].write_text(text.replace('filename = "', 'filename = "../'), encoding='utf-8')
    UPDATE_QUEUE[i] = f"+ {line}"

    count += 1
    if count >= 15:
        break

UPDATE_QUEUE = filter(lambda line: line != "", UPDATE_QUEUE)
UPDATE_FILE.write_text("\n".join(UPDATE_QUEUE), encoding='utf-8')
run(["packwiz", "refresh"])
