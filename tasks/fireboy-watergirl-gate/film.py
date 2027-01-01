"""Turns a recording into a video. It plays nothing again, and it is not part of the trials.

    pip install -r env/requirements.txt pillow imageio imageio-ffmpeg
    MUJOCO_GL=egl python film.py results/rounds/win-300.npz --out downloads/win.mp4 --seconds 5   # try five seconds first
    MUJOCO_GL=egl python film.py results/rounds/win-300.npz --out downloads/win.mp4

The big picture shows the whole level from above, as the player of the game sees it. The small one comes from a camera of the
robot that is at work. The score, the plan, the seed, the clock, and the speed are written on top. On a computer without a
graphics card, MUJOCO_GL=osmesa draws on the processor.
"""

import argparse
from pathlib import Path

import numpy as np

WIDE, HIGH, RATE = 1920, 1080, 30
INSET = (480, 270)
ASIDE, FOVY = 1.35, 45.5  # m and degrees: the camera of the level moves aside and sees more, so that the small picture hides nothing of it
WORDS = {
    "gem_lifted": "{robot} has a gem in its hand",
    "gem_collected": "{robot} collected a gem", "gem_lost": "{robot} lost a gem", "button_pressed": "{button} button pressed",
    "button_released": "{button} button released", "gate_open": "the gate is open", "gate_shut": "the gate is shut", "crossed": "{robot} is through the gate",
    "went_back": "{robot} went back", "docked": "{robot} is out", "left_exit": "{robot} left its exit", "gate_blocked": "{robot} blocks the closing gate: level lost",
    "partner_gem_taken": "{robot} took a gem of its partner: level lost", "gem_thrown": "a gem was thrown: level lost", "through_the_wall": "through the wall: level lost",
    "both_robots_are_out": "both robots are out: level completed", "nobody_can_open_the_gate": "nobody can open the gate anymore: level lost", "round_too_long": "stopped after 240 s",
}
BUSY = ("grasping", "placing", "pressing", "blocking the gate")


def watched(film, row, before):
    """The robot and the camera for the small picture: the one that handles something, and otherwise the same as before."""
    for robot, doing in zip(("red", "blue"), film["doing"][row]):
        if str(film["actions"][doing]) in BUSY:
            return robot, "wrist"
    return before[0], "front"


def caption(picture, film, now, row, robot, camera, speed):
    """Writes the numbers and the small frame onto a picture."""
    from PIL import Image, ImageDraw, ImageFont

    image = Image.fromarray(picture)
    draw = ImageDraw.Draw(image, "RGBA")
    big, small = ImageFont.load_default(34), ImageFont.load_default(26)
    past = [e for e in film["events"] if e["t"] <= now + 1e-6]
    goals = past[-1]["sub_goals"] if past else 0
    about = film["about"]
    off = f", rule off: {', '.join(about['rules_off'])}" if about["rules_off"] else ""
    draw.rectangle((0, 0, WIDE, 58), fill=(0, 0, 0, 170))
    draw.text((18, 9), f"plan {about['plan']}{off}   seed {about['seed']}   {now:5.1f} s   gems {int(film['score'][row])}/4   sub-goals {goals}/8   speed {speed:g}x", font=big, fill="white")
    recent = [e for e in past if now - e["t"] < 4.0][-3:]
    for at, event in enumerate(recent):
        words = WORDS[event["event"]].format(**{k: str(v) for k, v in event.items()})
        draw.rectangle((0, HIGH - 42 * (len(recent) - at), 24 + draw.textlength(words, font=small), HIGH - 42 * (len(recent) - at - 1) - 2), fill=(0, 0, 0, 170))
        draw.text((12, HIGH - 42 * (len(recent) - at) + 4), words, font=small, fill="white")
    left, top = WIDE - INSET[0] - 12, HIGH - INSET[1] - 12
    draw.rectangle((left - 3, top - 3, WIDE - 9, HIGH - 9), outline={"red": (220, 60, 40), "blue": (40, 110, 225)}[robot], width=3)
    draw.text((left + 8, top + 4), f"{robot} robot, {camera} camera", font=small, fill="white", stroke_width=2, stroke_fill="black")
    return np.asarray(image)


def frames(film, draw_level, speed, seconds, hold_s=2.5, begin=0.0):
    """Yields the finished pictures. `draw_level(row, camera)` renders one camera in the state of one row of the recording."""
    from PIL import Image

    who, last = ("red", "front"), float(film["t"][-1])
    times = np.arange(begin, min(last, seconds or last), speed / RATE)
    times = np.concatenate([times, np.full(0 if seconds and seconds < last else round(hold_s * RATE), last)])
    for now in times:
        row = min(int(np.searchsorted(film["t"], now)), len(film["t"]) - 1)
        who = watched(film, row, who)
        picture = draw_level(row, "level").copy()
        small = np.asarray(Image.fromarray(draw_level(row, "/".join(who))).resize(INSET))
        picture[HIGH - INSET[1] - 12:HIGH - 12, WIDE - INSET[0] - 12:WIDE - 12] = small
        yield caption(picture, film, float(now), row, *who, speed)


def main():
    asked = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    asked.add_argument("recording", type=Path)
    asked.add_argument("--out", type=Path, required=True)
    asked.add_argument("--speed", type=float, default=1.0)
    asked.add_argument("--seconds", type=float, help="only the first seconds of the round")
    asked.add_argument("--still", type=float, help="write one picture of this second in place of a video")
    asked = asked.parse_args()

    import mujoco

    from env import layout as lay
    from env import scene
    from env.recording import load

    film = load(asked.recording)
    if film["about"]["layout_version"] != lay.VERSION:
        raise SystemExit("this recording was made with another version of the layouts")
    model = scene.build(lay.layout_of(film["about"]["seed"])).compile()
    model.camera("level").pos[0] += ASIDE
    model.camera("level").fovy[0] = FOVY
    model.vis.global_.offwidth, model.vis.global_.offheight = WIDE, HIGH
    data, renderer = mujoco.MjData(model), mujoco.Renderer(model, HIGH, WIDE)
    show = mujoco.MjvOption()
    show.geomgroup[:] = [1, 1, 1, 0, 0, 0]

    def draw_level(row, camera):
        data.qpos[:] = film["qpos"][row]
        mujoco.mj_forward(model, data)
        renderer.update_scene(data, camera=camera, scene_option=show)
        return renderer.render()

    asked.out.parent.mkdir(parents=True, exist_ok=True)
    if asked.still is not None:
        from PIL import Image

        Image.fromarray(next(frames(film, draw_level, asked.speed, None, begin=asked.still))).save(asked.out)
        return
    import imageio.v2 as imageio

    with imageio.get_writer(asked.out, fps=RATE, codec="libx264", quality=None, output_params=["-crf", "27", "-preset", "slow"], macro_block_size=16) as video:
        for at, picture in enumerate(frames(film, draw_level, asked.speed, asked.seconds)):
            video.append_data(picture)
            if at % 300 == 0:
                print(f"{at / RATE:.0f} s of the video are done", flush=True)
    print(f"{asked.out}: {asked.out.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
