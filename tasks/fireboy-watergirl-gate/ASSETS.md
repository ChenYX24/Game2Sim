# Assets

The code in `env/scene.py` builds both rooms, the gate, the buttons, the pedestals, and the gems from boxes and cylinders. Nothing comes from the game: no picture, sound, map, character, or text. The only files of other people are those of the robot.

| File or folder | What it is | Made by | Source | License | Changes |
|---|---|---|---|---|---|
| `downloads/` | The model of the Stanford TidyBot, in `stanford_tidybot/`: the base, `tidybot.xml`, and five meshes in `assets/base/` | Stanford Interactive Perception and Robot Learning Lab, and the authors of MuJoCo Menagerie | [MuJoCo Menagerie, `stanford_tidybot`, commit 77fad60](https://github.com/google-deepmind/mujoco_menagerie/tree/77fad6025a4c754fafd0ae5954c43881f74e1cf7/stanford_tidybot) | MIT, in `downloads/stanford_tidybot/LICENSE` | The files stay as they are. `env/scene.py` changes the loaded model: a bin and a camera on the base, a limit for the force of the base, no weight on the arm, and the color of the base |
| `downloads/stanford_tidybot/assets/gen3` | The meshes of the arm, a Kinova Gen3 | Kinova inc. | The same folder. They were taken from [`kinova_gen3`](https://github.com/google-deepmind/mujoco_menagerie/tree/77fad6025a4c754fafd0ae5954c43881f74e1cf7/kinova_gen3) | [BSD 3-Clause](https://github.com/google-deepmind/mujoco_menagerie/blob/77fad6025a4c754fafd0ae5954c43881f74e1cf7/kinova_gen3/LICENSE) | None |
| `downloads/stanford_tidybot/assets/2f85` | The meshes of the gripper, a Robotiq 2F-85 | ROS-Industrial | The same folder. They were taken from [`robotiq_2f85`](https://github.com/google-deepmind/mujoco_menagerie/tree/77fad6025a4c754fafd0ae5954c43881f74e1cf7/robotiq_2f85) | [BSD 2-Clause](https://github.com/google-deepmind/mujoco_menagerie/blob/77fad6025a4c754fafd0ae5954c43881f74e1cf7/robotiq_2f85/LICENSE) | None |
| `results/rounds` | 17 recordings of our own trials | This task | `env/recording.py` | Apache 2.0 | |

**How to get them.** `python env/get_robot.py`, in this folder, downloads 22 files, 7 MB, from that fixed commit without an account. It compares each one with `env/robot.sha256` and keeps nothing that differs.
