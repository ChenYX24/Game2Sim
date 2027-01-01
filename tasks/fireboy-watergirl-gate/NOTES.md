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

The catalog suggests this part in one line. The plan was made by Claude and agreed with the author in general terms. No proposal was posted before the pull request.

## Measurements of the robot

@MEASURES@

## Done

- The rules, the layouts with 160 of them scanned, the scene, the skills, the detectors, and the plans
- The table with 16 seeds and 4 more that were played only once, and the other plans in `results/extra.csv`
- The way in for a model, and a script that wins through it
- A script for the videos. Everything except the drawing itself was tried

## Open

- **The videos.** Nobody has seen this level in a picture yet. Check in the first one that the gems are easy to see, and that the camera at the wrist is not hidden by the hand. So far only rays were sent from each camera, and they meet what they should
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

## Shortcuts that were tried

| Plan | What it does | With all rules on | With its rule off |
|---|---|---|---|
@SHORTCUTS@

Also tried: a gem on top of a button. It weighs 0.8 N, and the cap needs 17 N, so nothing happens (`tests/test_reset.py`). Reaching over the wall is not possible: it is 1.75 m high, and the hand ends at 1.64 m when the arm is stretched upward.

## Things to know

- Any change in `env/` or `policies/` makes the table old. `film.py` and `extra.py` lie outside for this reason.
- `env/layout.py` has a `VERSION`. Raise it when an old seed gives another layout.
- Halving the time step to 1 ms changed no ending: `win` on seed 100 took 59.39 s and `lose` on seed 101 took 43.48 s, as before within 0.1 s. This was tried once on an earlier version, before the event `gem_lifted` came in.
