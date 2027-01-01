"""Draws a few pictures of a recorded round, to judge the look of the temple before a video is made.

    python look/stills.py results/rounds/win-300.npz --second 20 --out downloads/stills
"""

import argparse
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from env import layout as lay
from env.recording import load
from look.view import View, from_to

WIDE, HIGH = 1920, 1080


def main():
    asked = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    asked.add_argument("recording", type=Path)
    asked.add_argument("--second", type=float, default=20.0)
    asked.add_argument("--out", type=Path, default=Path("downloads/stills"))
    asked.add_argument("--only", nargs="*", help="names of pictures, in place of all")
    asked = asked.parse_args()
    from PIL import Image

    film = load(asked.recording)
    plan = lay.layout_of(film["about"]["seed"])
    view = View(plan, WIDE, HIGH)
    row = min(int(np.searchsorted(film["t"], asked.second)), len(film["t"]) - 1)
    (bx, by, _), gate = plan["buttons"]["near"], plan["gate_y"]
    far = plan["exits"]["red"]
    cameras = {
        "corner": from_to((-3.0, -1.9, 1.7), (-0.6, 1.2, 0.5)),
        "gate": from_to((-1.9, gate - 1.2, 1.1), (0.0, gate, 0.8)),
        "button": from_to((bx + 0.5, by - 0.75, 0.95), (bx, by, 0.42)),
        "exit": from_to((1.6, far[1] - 1.1, 1.3), (3.8, far[1], 0.5)),
        "level": "level", "shut": from_to((1.7, gate - 1.5, 1.5), (0.0, gate, 0.75)), "red_front": "red/front", "blue_wrist": "blue/wrist",
    }
    asked.out.mkdir(parents=True, exist_ok=True)
    for name, camera in cameras.items():
        if asked.only and name not in asked.only:
            continue
        begin = time.time()
        picture = view.picture(film["qpos"][row], camera)
        Image.fromarray(picture).save(asked.out / f"{name}.png")
        print(f"{name}: {time.time() - begin:.1f} s, mean brightness {picture.mean():.0f}", flush=True)


if __name__ == "__main__":
    main()
