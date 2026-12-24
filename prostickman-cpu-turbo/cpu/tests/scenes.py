"""Build small test plans in a private lab using only licensed upstream assets."""

import json
import shutil
import subprocess
import sys
from pathlib import Path


def prepare(root, work):
    for name, light in [("church", "interior"), ("night", "night")]:
        project = work / name
        shutil.copytree(root / "templates/film_example", project)
        shutil.copytree(root / "examples/lightning-spear/sets", project / "sets")
        source = project / "film.json"
        data = json.loads(source.read_text())
        data["places"]["platform"].update(set=name, light=light)
        source.write_text(json.dumps(data))
        subprocess.run(
            [sys.executable, str(root / "tools/film_plan.py"), "check", str(source)],
            check=True,
        )


if __name__ == "__main__":
    prepare(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve())
