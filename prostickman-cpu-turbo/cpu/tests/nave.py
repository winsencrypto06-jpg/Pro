"""Reposition the *test plan* inside the church without changing any kit file."""

import json
import shutil
from pathlib import Path


def relocate(value):
    if isinstance(value, dict):
        for name, v in value.items():
            if name == "via":
                for point in v:
                    relocate({"pos": point})
                continue
            if (
                name in ("pos", "aim", "via")
                and isinstance(v, list)
                and len(v) == 3
                and all(isinstance(x, (int, float)) for x in v)
            ):
                v[1] -= 8.7
                v[2] -= 30.38
            else:
                relocate(v)
    elif isinstance(value, list):
        for v in value:
            relocate(v)


if __name__ == "__main__":
    shutil.copytree("church", "nave", ignore=shutil.ignore_patterns("out"))
    path = Path("nave/film.json")
    data = json.loads(path.read_text())
    relocate(data)
    path.write_text(json.dumps(data))
