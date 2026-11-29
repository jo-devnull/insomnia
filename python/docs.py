import tomllib
from pathlib import Path

ROOT = Path(__file__).parent.parent

def get_mods() -> dict[str, list[Path]]:
  mods = {}

  for file in (ROOT / "mods").glob("**/*.pw.toml"):
    if file.name.startswith("!"):
      continue

    category = file.parent.name

    if category == "dependency":
      continue

    if category not in mods:
      mods[category] = []

    mods[category].append(file)

  return mods

def get_link(file: Path, meta: dict):
    if not 'update' in meta:
       return '#'

    slug = file.name.replace('.pw.toml', '')
    update = meta['update']

    if 'modrinth' in update:
        return f'https://modrinth.com/mod/{slug}'
    elif 'curseforge' in update:
        return f'https://www.curseforge.com/minecraft/mc-mods/{slug}'
    elif 'github' in update:
        return f'https://github.com/{update['github']['slug']}'

    return '#'

def main():
  mods = get_mods()

  for category in mods:
    print(f'# {category.title()}')
    print()

    for mod in mods[category]:
        meta = tomllib.loads(mod.read_text(encoding='utf-8'))
        link = get_link(mod, meta)
        name = f"~{meta['name']}~" if link == '#' else meta['name']
        print(f'- [{name}]({link})')

    print()

if __name__ == "__main__":
  main()
