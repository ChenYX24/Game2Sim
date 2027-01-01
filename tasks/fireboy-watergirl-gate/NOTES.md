# Notes

For the next person or assistant who works on this folder.

## The brief

- **Part:** two rooms, one gate, and a button on each side. The gate is open only while somebody holds a button. Each of two robots has a gem in each room and an exit in the far room.
- **Ability:** cooperation. One body cannot get through, whatever it does: the near button is at least 2.6 m from the gate, and the gate shuts in 2.6 s.
- **Winning plan:** the one that gets through first stops and holds the far button for its partner.
- **Losing plan:** the same, but it goes on to its gem and its exit.
- **Shortcut:** stand in the gateway, so that the gate cannot shut, and squeeze through together.
- **Robots:** two TidyBots with a gripper. The work is driving, so wheels are enough, and one hand is enough to press and to grasp.
- **Left out:** see RULES.md.

The catalog suggests this part in one line. The plan was made by Claude and agreed with the author in general terms. No proposal was posted before the pull request. Issue #31 proposes a larger version of the same part, with three chambers, pools, a lever, and a crate. This one was built separately, and nothing was taken from there.

## Measurements of the robot

Measured once, on seed 100, with `red` and its near gem.

- The fingers press with 52 N from each side. The gem weighs 0.8 N
- After nine drives and three sudden stops, the gem had moved about 10 mm in the hand. It did not fall, but it does slip
- Grasping takes 3.7 s, putting it into the bin 2.5 s, and pressing 2.5 s
- The hand pushes the button with about 27 N, and the cap goes down as far as it can
- The gate opens within 2.6 s, and after the button is let go it is shut within 2.8 s

## Done

- The rules, the layouts with 160 of them scanned, the scene, the skills, the detectors, and the plans
- The table with 16 seeds, 4 that were played again after every change, and 60 new ones that were played once, all four conditions on each. The other plans stand in `results/extra.csv`
- The way in for a model, and a script that wins through it
- The dressed level in `look/`, looked at in pictures of seed 300 from eight sides, and the script for the videos

## Open

- **Other layouts in pictures.** Only seed 300 was drawn. The stones, the columns, and the rubble differ with the seed
- A comparison with the game: how fast a door moves, what happens under a closing door, and whether a character can leave its exit again
- A run on GitHub or any other computer
- A model that plays

## Failed, and why

- **A trial took 26 s for 59 s of the level.** The detectors ran after each step of 2 ms in Python and cost more than the physics. They now look every 10 ms. None of them follows a blow, and the shortest time that counts is 50 ms.
- **The fingertips touched the pedestal while grasping.** The trace showed nothing, the list of contacts did. The hand now closes 11 mm higher.
- **The camera at the base of the TidyBot looked into our bin.** It is still in the model, and the robots use a camera of our own at the front edge of the bin.
- **Both gems were dropped onto the same spot of the bin**, and with higher gems the second one would have come to lie on the first. The bin is wider now, and the arm turns to the left half for the first gem and to the right half for the second.
- **A gem counted as lost for 0.6 s (seed 108).** The fingers brought the second gem and touched the first one, and the detector took this for a hand that takes it out. Once a gem lies in the bin, only leaving the bin ends it now.
- **The same touch counted as lifting the first gem (seed 108).** A gem is lifted only while it touches nothing but the fingers.
- **The memory grew from 214 to 283 MB over three trials in one process.** A level and its robots hold each other, so Python kept the old one. `run()` now frees it first, and the peak stays at 212 MB.
- **A single robot pulled the shut gate open.** It leaned on the panel and drove sideways, and friction opened the gate by 0.35 m. The force of the gate is 60 N, and a base pushes with up to 400 N. The rule against blocking catches this after 0.2 s. We kept the force, because a stronger gate would push the robots around.

- **The first pictures had holes.** MuJoCo ties the near limit of every camera to the size of the model, and the desert made the model 20 times as large. `look/temple.py` now sets this size itself.
- **The side of the wall that the film shows lay in the dark.** The sun stood on the other side. It is behind the camera now.
- **From the front, the wall hid the robot in the gateway.** Rays from 50 places to both robots, over a whole round, found the place of the camera in `film.py`. The camera `level` of a model still sees the wall from its narrow side, so a model also gets the camera `gate`.
- **Two arches behind the exits hid half of each exit** in the film. They stand on the back wall now.
- **The first stone had joints of its own**, so the cut stones looked as if they were built twice. The walls use a stone without joints.
- **`point()` once built the dressed level too**, and a round through the tools took 382 MB. It uses the shapes of the trial again, and the peak is 214 MB. The tests of the reset kept every level they made and grew to 761 MB. They free them now and stay at 219 MB. The table was not touched by this: its plans never call `point()`.

## Shortcuts that were tried

| Plan | What it does | With all rules on | With its rule off |
|---|---|---|---|
| `wedge` | The first robot stands in the gateway, and both squeeze through before it shuts | `gate_blocked` in every trial of the table, score 25 | Wins on all 8 seeds tried, 400 to 407, after 50 to 55 s. It is quicker than the winning plan |
| `dash` | One robot presses, lets go, and races the gate | It comes too late and waits until the clock ends the level, on seeds 400 and 401 | No rule stops it, only the way of 2.6 m |
| `drag` | One robot leans on the shut gate and pulls it open by friction | `gate_blocked` after 9 s, on seeds 400 and 401 | Not tried |
| `lift_partners_gem` | A robot takes the gem of its partner | `partner_gem_taken`, on seed 400 | Not tried |
| `throw` | A robot throws its gem | `gem_thrown`, on seed 400 | Not tried |
| `lose` | The losing plan | `nobody_can_open_the_gate` | Without `exit_keeps_robot`, nothing is lost for good, but the plan does not turn back: the clock ends the level on seed 400 |

Also tried: a gem on top of a button. It weighs 0.8 N, and the cap needs 17 N, so nothing happens (`tests/test_reset.py`). Reaching over the wall is not possible: it is 1.75 m high, and the hand ends at 1.64 m when the arm is stretched upward.

## Things to know

- Any change in `env/` or `policies/` makes the table old. `film.py` and `extra.py` lie outside for this reason.
- `env/layout.py` has a `VERSION`. Raise it when an old seed gives another layout.
- Halving the time step to 1 ms changed no ending on seed 400: `win` took 58.03 s in place of 58.07, `lose` 42.74 in place of 42.76, and `wedge` 20.83 in place of 20.85. This was tried once.
