"""Build a complete Pages artifact in a fresh output directory."""
import argparse
import json
from pathlib import Path
import re
import shutil


def build(source, output, revision):
    if not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("Expected the checked-out Git commit SHA")
    output.mkdir(parents=True, exist_ok=False)
    assets = ("app.js", "print.js", "release.js", "config.js", "styles.css", "print.css")
    folder = output / "releases" / revision
    folder.mkdir(parents=True)
    for filename in ("data.json", "category-icons.json"):
        json.loads((source / filename).read_bytes())
        shutil.copyfile(source / filename, folder / filename)
        shutil.copyfile(source / filename, output / filename)
    for filename in assets:
        shutil.copyfile(source / filename, output / filename)
    for filename in ("index.html", "print.html"):
        html = (source / filename).read_text()
        for asset in assets:
            html = html.replace(f'"{asset}"', f'"{asset}?v={revision}"')
        (output / filename).write_text(html)
    (output / "release.json").write_text(json.dumps({"revision": revision}) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("revision")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    build(Path(__file__).resolve().parent, args.output, args.revision)
