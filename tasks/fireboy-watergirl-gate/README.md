# Fireboy and Watergirl: hold the gate for your partner

Two robots have to get from one room into the next, pick up their gems, and reach their exits. The gate between the rooms is open only while one of them holds down a button, and there is one button in each room. So the robot that gets through first has to stop and hold the far button for the other one. If it goes on to its own exit, its partner is shut out for good. A score of 100 means that all four gems are collected and that both robots got through the gate and out.

## What is in this folder

1. [RULES.md](RULES.md) holds the rules, their sources, and every number that we chose ourselves.
2. [env/layout.py](env/layout.py) turns a seed into a layout and finds faults in it, [env/scene.py](env/scene.py) builds it in MuJoCo, and [env/world.py](env/world.py) runs it and watches what happens.
3. [env/rules.py](env/rules.py) decides what an event means, and [env/robot.py](env/robot.py) holds the skills that all plans share.
4. [env/interface.py](env/interface.py) is the way in for a model: pictures and numbers come out, and tools go in.
5. [policies/plans.py](policies/plans.py) holds all plans. The winning and the losing plan are one function with one switch.
6. [results/trials.csv](results/trials.csv) has a row for every trial, [results/rounds/](results/rounds) a full recording for every seed, and [results/extra.csv](results/extra.csv) the plans and rules that the table leaves out.
7. [look/](look) dresses the level as the corner of a ruined temple under the open sky. Only pictures use it, and the trials never do.
8. [film.py](film.py) turns a recording into a video, and [extra.py](extra.py) plays what stands in `extra.csv`.

## Task

- Task ID: `fireboy-watergirl-gate`
- Proposal: none was posted before the pull request. [Issue #31](https://github.com/primorLee/Game2Sim/issues/31) proposes a larger version of the same part. This one was built separately
- Authors, three at most, and what each one did: [@ChenYX24](https://github.com/ChenYX24) is responsible for this task. What the author decided and checked by hand stands in the pull request
- Others who helped: nobody
- Ability: cooperation
- Decision being tested: whether the robot that gets through the gate first stops to hold the far button, or goes on to its own exit
- Length: in every winning trial 8 scored sub-goals, which are 4 gems collected, 2 robots through the gate, and 2 robots out. Four kinds of action: driving, grasping, placing, and pressing. In a trace they show as `crossed` and `docked`, `gem_lifted`, `gem_collected`, and `button_pressed`
- Changes to the rules of the game: two rooms on one floor in place of platforms, hands in place of feet on the buttons, no liquids, no blocks. An exit takes only a robot that has its gems, and keeps it. See [RULES.md](RULES.md#kept-changed-left-out)

## Environment

- Simulator and version, hardware, dependencies: MuJoCo 4.2.0 and NumPy 2.4.6, with Python 3.11 or later. One processor core and 250 MB of memory. No graphics card, except for pictures
- Robot: two Stanford TidyBots, each with a base that slides and turns, a Kinova Gen3 arm, and a Robotiq 2F-85 gripper, from MuJoCo Menagerie. Each carries a bin on its front. The base drives at up to 0.5 m/s, and no policy can go faster, because `Robot.advance()` limits it below the skills
- What the policy sees: a model gets a picture of the whole level, as the player has it, a picture of the gate, and two cameras on each robot, one at the front and one at the wrist. It also gets the clock, the gems of each robot, and the pose of each base. It does not get the places of things, whether its fingers hold something, whether a button is down, or how wide the gate is open. **Our own plans read the true state.** They show that a level can be won, and not that everything needed can be seen
- What the policy controls: a model starts tools, such as `go_to_work`, `grasp`, `stow`, `press`, `let_go`, and `drive`. Below them, a policy sets the speed of each base in m/s and rad/s, the place of the hand in m, and the fingers, 50 times a second. The physics runs in steps of 2 ms
- Start and seeds: a seed decides which robot goes first and on which side of the room it works, where the gate, the buttons, the gems, the exits, and the robots are, and to which side the gate slides. Seeds 100 to 119 were used for building, and seeds 0 to 159 for the scan of the layouts. The table uses 300 to 315. The new seeds of the table are 400 to 403, which had also been played before the last change, and 500 to 559, which nobody had looked at before. `extra.csv` uses 400 to 407. Seeds from 1000 on are free for training
- What is simplified:
  - The base slides on joints. It cannot tip or skid, and it has no wheels that turn. It pushes with up to 400 N
  - Gravity does not pull on the arm, as if its motors always held it up
  - The hand moves in one plane in front of the robot, and the robots stand at a fixed distance of 0.58 m from what they work on
  - The gate slides into a slot of the wall and touches only robots and gems. It pushes with up to 60 N
  - The rules decide when a button opens the gate, when a gem counts, and when an exit takes a robot. An exit switches the base of its robot off
  - The pedestals, posts, and walls cannot be knocked over. The outer walls are drawn low and reach higher for contact, so that the big camera can look over them
  - The pictures show more than the physics has: carved stone, cut gems, wooden bins, sand, and ruins outside. Where a robot touches something, what is drawn lies within 5 mm of the contact shape, and within 4 cm on walls and frames
  - The gems are plain boxes, 40 mm wide, held by friction. Nothing is fastened to a hand

### Your own policy

**In Python.** A policy is a function in `policies/plans.py`. It gets the running level and returns a generator, which is advanced 50 times a second. `nothing` is the shortest one. `run_trials.py tasks/fireboy-watergirl-gate --try <its name> --seeds 1000` plays it and leaves the table alone. A fair policy reads only `Session.look()` and `Session.point()`. `level.plan`, `level.data`, and the detectors such as `level.pressed` are the true state.

**With a model.** `Session` takes the running level or starts one of its own. The level stands still while the model thinks.

```python
from env.interface import BRIEFING, TOOLS, Session

play = Session(seed=1000)              # BRIEFING tells the rules in words, TOOLS describes the tools
seen = play.look()                     # seen["pictures"]["level"] is an array of 720 x 1280 x 3
place = play.point("level", 412, 305)  # the place in the room that a pixel shows, as x, y, z
play.start("red", "go_to_work", x=place[0], y=place[1])
play.start("blue", "drive", x=-0.8, y=0.1, heading=0.0)
play.wait(20)                          # lets the level run until a robot is done, and for 20 s at most
```

[policies/by_tools.py](policies/by_tools.py) wins a level with these tools alone. In the place of a model that looks at the picture, it computes the pixel of each thing. No model has played yet.

## Run it

From the root of the repository:

```bash
pip install -r tasks/fireboy-watergirl-gate/env/requirements.txt
python tasks/fireboy-watergirl-gate/env/get_robot.py  # 7 MB, no account
python skills/game2sim/scripts/run_trials.py tasks/fireboy-watergirl-gate --try nothing  # one round in which nobody acts, to see that it works
python skills/game2sim/scripts/run_trials.py tasks/fireboy-watergirl-gate --replay --only win --seeds 300
python skills/game2sim/scripts/run_trials.py tasks/fireboy-watergirl-gate --replay
python skills/game2sim/scripts/check_task.py tasks/fireboy-watergirl-gate
```

The fourth command repeats one row of the table. One trial takes 2 to 9 s of processor time. On our computer, which was busy with other work, it took 4 to 40 s. All 320 trials took 33 minutes of processor time. The peak memory was 224 MB. Every round leaves a recording in `recordings/`, which git ignores.

Pictures and videos need the surfaces of the temple, 18 files, 13 MB. The renderer is Filament, which comes with MuJoCo. On a computer without a graphics card, set `G2S_SOFTWARE=1`. The processor then needs about 2 s for a frame:

```bash
cd tasks/fireboy-watergirl-gate
pip install pillow imageio imageio-ffmpeg
python look/get_textures.py
python film.py results/rounds/win-300.npz --out downloads/win.mp4 --seconds 5
```

## Results

<!-- results -->
| Condition | Plan | Completed | Timeouts | Mean time (s) | Mean score of the game | Mean benchmark score |
|---|---|---|---|---|---|---|
| Winning plan | `win` | 16/16 | 0 | 58.11 | 4 | 100 |
| Losing plan | `lose` | 0/16 | 0 | 42.7 | 3 | 62.5 |
| Losing plan, tested rule off | `lose` | 16/16 | 0 | 68.93 | 4 | 100 |
| Shortcut | `wedge` | 0/16 | 0 | 21.4 | 2 | 25 |
| Winning plan, new seeds | `win` | 64/64 | 0 | 58.19 | 4 | 100 |
| Losing plan, new seeds | `lose` | 0/64 | 0 | 42.85 | 3 | 62.5 |
| Losing plan, tested rule off, new seeds | `lose` | 64/64 | 0 | 69.03 | 4 | 100 |
| Shortcut, new seeds | `wedge` | 0/64 | 0 | 21.58 | 2 | 25 |
<!-- /results -->

- **What the table shows.** The two plans differ only in what the first robot does after the gate. When it holds the far button, all 80 levels are completed. When it goes on, all 80 end with `nobody_can_open_the_gate`, and never with the clock. When the gate no longer needs a held button, the same losing plan completes all 80
- **New layouts.** 60 of the 64 new seeds, 500 to 559, were played once after the last change of the code, with all four conditions. The other 4, 400 to 403, had been played before, so they are new to the table and not to us
- **The shortcut needs a rule of our own.** `wedge` keeps the gate from closing with its body, and `no_gate_blocking` ends the level. Without this rule, `wedge` wins on all 8 seeds that we tried, 400 to 407, and it is a few seconds quicker than the winning plan. We found no source that says what the game does there, see [RULES.md](RULES.md#what-the-player-cannot-do)
- **Repeats.** 9 rows were played again on the same computer and came out the same. Nobody has run this task on another computer

- Videos: a win and a loss are rendered, and the links follow as soon as the author has put them online. [film.py](film.py) made them from `results/rounds/win-300.npz` and `results/rounds/lose-300.npz`. Both show the whole round at normal speed. The one of the losing plan stops twice to say what went wrong
- Recordings: the winning trial of each of the 80 seeds and the losing trial of seed 300, 20 rows a second, 18 MB, in [results/rounds/](results/rounds). [env/recording.py](env/recording.py) says what is in them
- What was checked in the original game, and what only in simulation: nothing was checked in the game, and nobody has played it for this task. The rules come from four web pages, and everything else was seen in simulation only
- Checks that do not pass or do not apply, and why: none
- What was not tested: a comparison with the original game, a model or a learned policy, a real robot, and the pictures of other seeds than 300

## Work record

- Human hours: to be filled in by the author
- What an AI assistant did, and who verified it: Claude (Claude Opus 5.6, in Claude Code) read the sources, wrote the code, the tests, and these pages, and played the trials. The pull request says what the author has verified
- Attempts that failed, and what fixed them: see [NOTES.md](NOTES.md#failed-and-why)
- Help from the core team: none, apart from the Skill and its scripts
- Known limits: the plans always stand in the same way in front of a thing, so the level asks little of grasping. The decision is a single one, and a policy that has read the briefing may guess it. Both robots obey one policy, so this tests whether it plans for two bodies, and not whether two strangers understand each other
