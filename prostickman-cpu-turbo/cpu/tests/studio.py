"""Build technical fixture episodes from local kit files. Never package their assets."""

from pathlib import Path
import shutil
import json
import subprocess
import sys


def generate(root, d, mode):
    shutil.copytree(root / "templates/film_example", d)
    film = d / "film.json"
    data = json.loads(film.read_text())
    if mode == "studio":
        lib = root / "library/pbr_starter_v2"
        (d / "sets").mkdir()
        shutil.copyfile(Path(__file__).with_suffix(".mjs"), d / "sets/studio.js")
        for file in ["hdri/cloudy_day_2k.hdr"] + [
            "glb/" + name + ".glb"
            for name in [
                "ww2_tank_hero",
                "tree_broad",
                "wood_crate",
                "boulder",
                "grass",
            ]
        ]:
            (d / file).parent.mkdir(exist_ok=True)
            shutil.copyfile(lib / file, d / file)
        tex = Path("tex/brown_mud_rocks_01")
        shutil.copytree(lib / tex, d / tex)
        data["places"]["platform"].update(set="studio", light="tropical_day")
        data["realism"] = dict(
            env_hdr="hdri/cloudy_day_2k.hdr",
            env_background=True,
            env_intensity=0.48,
            shadow_px=4096,
            tone="neutral",
            sun_follow=True,
            exposure=1.02,
        )
    elif mode == "crowd":
        for i, name in enumerate(
            [
                "darklord",
                "evilqueen",
                "railway",
                "mobboss",
                "burglar",
                "catburglar",
                "henchman",
                "sorcerer",
                "swindler",
                "robot",
            ]
        ):
            data["cast"][name] = dict(
                puppet="cast:sheet14/" + name,
                height=1.65 + (i % 3) * 0.07,
                heads_tall=2.9,
            )
            data["acts"].append(
                dict(
                    who=name,
                    at=0,
                    pos=[(i - 5) * 0.86, 0.95 if i % 2 else 1.95, 0],
                    view="front",
                    dir=1,
                    pose="stand",
                )
            )
    else:
        raise ValueError(mode)
    film.write_text(json.dumps(data))
    subprocess.run(
        [sys.executable, root / "tools/film_plan.py", "check", film], check=True
    )


if __name__ == "__main__":
    generate(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), sys.argv[3])
