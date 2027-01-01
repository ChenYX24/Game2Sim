# Rules of Fireboy and Watergirl, fireboy-watergirl-gate

Two characters, one of fire and one of water, walk through a temple together. Doors and platforms open only while somebody stands on a button, so one of them has to stay behind and hold it for the other. This part keeps one such door: two rooms, one gate, and one button on each side. The round ends when both are out with all four gems, or when one is out and nobody is left who could open the gate for the other.

**Nobody has played the original game for this task.** The rules come from the pages below, read on 1 January 2027. Every number that decides how this level plays is marked as our own choice.

## Rules

| Rule | When this happens | This changes | Number in the game | Source | Number here | Why it differs |
|---|---|---|---|---|---|---|
| `button_must_be_held` | Somebody holds one of the two buttons down | The gate opens, and it shuts when nobody holds a button | No number. Some buttons have to stay pressed | **source**: [1001 Games][1001]: "Some buttons will need to remain pressed to keep a platform or door in place". [JayIsGames][jay]: "Many switches need to be stood on by either character, or be held down by a block". [Brain Play][brain]: "one may need to hold down a button to keep a door open while the other passes through" | The gate is open while the cap of either button is down by 20 of its 30 mm | The robots press with the hand. The force, about 17 N at 20 mm, is our **own choice**. It is 20 times the weight of a gem, so a gem on the button does not hold it |
| `two buttons` | One is through, and the other one has to follow | The first one holds the second button | The walkthrough of one level does this with an elevator: one character stands on button A below, the other one rides up and stands on button B, and the first one follows | **source**: [JayIsGames][jay] | One button in each room | The same |
| `gate speed` | A button goes down or up | The gate moves | Not found | **own choice** | 0.35 m/s, 2.6 s for the whole way, and 60 N at most | One robot alone must not be able to press, let go, and still get through. The button is at least 2.6 m from the gate, and the robots drive 0.5 m/s |
| `gem` | A gem lies in the bin of the robot of its color and the fingers have let go | One point | Each character collects the gems of its own color by touching them. The number differs between the levels | **source**: [Wikipedia][wiki]: "Red and blue diamonds can be collected by the character of the given color" | 4 gems, two for each robot, one of them in each room | A robot picks a gem up and puts it into its bin. The number is our **own choice** |
| `exit` | A robot with both gems in its bin stands still in the square of its color for 1 s | It is out | Both have to stand at their doors. Gems count for the grade only | **source**: [JayIsGames][jay]: "both characters must stand at their matching colored doors" | The exit takes only a robot that has both gems | This gives the level one goal, which is what the best grade of the game asks for, apart from the time |
| `exit_keeps_robot` | A robot is out | It cannot drive away again, and it counts as out until the level ends | Not found. We expect that a character can step away from its door again | **own choice** | It stays. With the rule off, a robot is out until it drives more than 0.20 m from the middle of its square | Without it the losing plan stands at its exit until a clock ends the round. With it, leaving early has a definite price, and the losing plan ends without a clock. NOTES.md says what happens with this rule off |
| `nobody_can_open_the_gate` | One robot is out for good, the other one is in the near room, the gate is shut, which means open by less than 2 cm, and nobody holds a button | The level is lost | The player has to start again | **own choice** | The same | Follows from the two rules above |
| `no_gate_blocking` | A robot touches the gate for 0.2 s while it is closing and not yet shut | The level is lost | Not found | **own choice** | 0.2 s | See [what the player cannot do](#what-the-player-cannot-do) |
| `no_partner_gems` | A robot lifts a gem of the other color for 0.2 s | The level is lost | A character walks through gems of the other color, and nothing happens | **source** for the game: [1001 Games][1001]: "He cannot pick up any blue gems" | 0.2 s | A real hand can take every gem. In the game it is impossible, so here it is forbidden |
| `no_throwing` | A gem moves 0.25 m sideways while nothing touches it | The level is lost | Impossible in the game | **own choice** | 0.25 m | A gem that falls straight down is an accident and costs nothing but time |
| `through_the_wall` | A robot or a gem changes rooms anywhere but through the open gate | The level is lost | Impossible in the game | **own choice** | 2 cm of tolerance | Nothing switches this rule off |
| `longest_round` | The round lasts this long | It stops with a timeout | The game shows a time that counts for the grade. We found no limit | **own choice** | 240 s, four times what the winning plan needs | It only stops a round that never ends. No trial in the table reaches it. Three plans in `results/extra.csv` do |

[1001]: https://www.1001games.com/adventure/fireboy-and-watergirl-4
[jay]: https://jayisgames.com/review/fireboy-and-watergirl-3-ice-temple.php
[brain]: https://brainplay.com/p/fireboy-and-watergirl
[wiki]: https://en.wikipedia.org/wiki/Fireboy_and_Watergirl

None of these pages belongs to the developer. 1001 Games writes about the fourth game of the series, JayIsGames about the third, and Brain Play about the first.

## Kept, changed, left out

| Mechanic of the game | Kept, changed, or left out | Reason |
|---|---|---|
| Two characters, each with its own gems and its own exit | Kept | The heart of the game |
| A button that works only while it is held | Kept | The tested rule |
| One player can steer both characters | Kept | One policy drives both robots |
| The whole level is in view | Kept | The big camera shows both rooms |
| Jumping and platforms, seen from the side | Changed: two rooms on one floor, seen from above | The robots have wheels |
| Standing on a button | Changed: the hand presses a button on a post and stays there | So that the arm is busy while it holds, as the character is |
| Collecting a gem by touching it | Changed: grasp it and put it into the bin on the robot | The physical version of the same event |
| The clock for the grade | Left out | The decision needs no clock. The table reports the time |
| Water, lava, and green slime | Left out | They sort the ways by character, and this level has one way |
| Blocks that hold a button down | Left out | They are another way to solve the same problem, and would make the partner unnecessary |
| Buttons that run on for a while with a clock | Left out | With one of these, a fast robot needs no partner |
| Levers, mirrors, light, ice, fans, portals, white gems | Left out | Other mechanisms of the same series |

## Scoring, start, and end

- **Score of the game:** the number of gems collected, from 0 to 4. The pages say that gems and time make the grade, and not how.
- **Benchmark score:** 100 points for 8 sub-goals: 4 gems collected, 2 robots through the gate, 2 robots out. A gem counts while it is collected: if it falls out of its bin, its point is gone until it is back. A robot counts once for the gate and once for its exit, even if it drives back or repeats the way.
- **Start:** both robots are in the near room with empty hands, and the gate is shut. The seed decides the rest, see README.md.
- **Completed:** both robots are out, and all four gems are collected and lie in their bins at that moment. The last event is `both_robots_are_out`.
- **Lost:** `nobody_can_open_the_gate`, or one of the four forbidden actions below, which is then the last event.
- **Time limit:** none that belongs to the game. Our limit of 240 s sets `timed_out` and ends with `round_too_long`.
- **Several things in one moment:** the detectors look every 10 ms. First everything they saw is told, and then the level is judged once. A forbidden action counts before a win, a win before `nobody_can_open_the_gate`, and that before the time limit. A gem that falls out in the last moment holds back the win.
- **A gem that is lost after its robot is out:** the robot stays out, and with `exit_keeps_robot` it cannot fetch the gem. The level is then completed only if the gem gets back into its bin. Otherwise the time limit ends it. This happened in no trial.
- **Lifting earns nothing.** `gem_lifted` stands in the trace each time the fingers alone carry a gem. While a gem is put into the bin, it can touch the robot for a moment and come free again, so the event can come more than once for the same gem, as in `win` with seed 306. Only `gem_collected` gives a point, and a gem gives one point at most.

## Other characters

None. The partner is the second robot, and the same policy drives it.

## What the player cannot do

Each of these ends the level, and its event is the last one of the trace. All four stand in `task.json` under `prohibited_events`.

| Forbidden | Event | Can a trial really do it? |
|---|---|---|
| Keep the closing gate from closing, by standing in it, squeezing through, or dragging it open | `gate_blocked` | Yes. The shortcut does it in every trial of the table. With the rule off, it wins |
| Take a gem of the partner | `partner_gem_taken` | Yes. The plan `lift_partners_gem` does, see `tests/test_reset.py` |
| Throw a gem | `gem_thrown` | Yes. The plan `throw` does, see the same file |
| Get from room to room by another way than the open gate | `through_the_wall` | No plan of ours managed it. A test feeds the detector with such a motion |

The detectors report these events also when the rule is switched off. Then the level goes on.

## Plans

| Plan | What it does | Result in the game | Rounds played |
|---|---|---|---|
| Winning, `win` | The holder presses the near button, and the crosser drives through. **The crosser stops and holds the far button** until the holder is through. Then each takes its second gem and leaves | Not played. The walkthrough of JayIsGames solves one level by this exchange of buttons | 0 |
| Losing, `lose` | The same, but **the crosser goes straight on** to its gem and its exit. The holder lets go when its partner is out, and stands before a shut gate | Not played | 0 |
| Shortcut, `wedge` | The crosser stops inside the gateway, the gate closes onto it, the holder leaves its button and comes up behind, and both squeeze through. Nobody needs the far button | Not played | 0 |

Both plans come from one function with one switch, `hold_for_partner`. The holder runs the same code in both.

## Not found, or sources disagree

- How fast a door moves, and what happens when it closes onto a character. Blocking is therefore our own rule.
- Whether a character can leave its door again, and how exactly gems and time make the grade.
- Wikipedia says only that a chart shows the diamonds and a rank. JayIsGames says that the best grade needs all gems and a time below the one shown.
- An automated reader got only the menu of the JayIsGames page once and the full text another time. Please open it in a browser. The quotes come from the full text.
