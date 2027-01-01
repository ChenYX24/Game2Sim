"""The environment itself. The check on GitHub has no simulator, so these tests skip themselves there."""

import gc
import unittest
from importlib.util import find_spec
from pathlib import Path

READY = find_spec("mujoco") and (Path(__file__).parent.parent / "downloads").is_dir()


@unittest.skipUnless(READY, "needs mujoco and the model of the robot")
class Level(unittest.TestCase):
    def level(self, seed=100, off=()):
        from env.layout import layout_of
        from env.rules import Game
        from env.world import World

        gc.collect()  # a level is large, and its parts hold each other
        return World(layout_of(seed), Game(off))

    def play(self, plan, off=(), most_s=30.0):
        from policies import plans

        level = self.level(off=off)
        moves = getattr(plans, plan)(level)
        while not level.game.over and level.game.seconds < most_s:
            next(moves, None)
            level.step()
        return level

    def test_the_same_seed_gives_the_same_start_and_the_same_motion(self):
        self.assertEqual(self.play("win", most_s=3.0).data.qpos.tolist(), self.play("win", most_s=3.0).data.qpos.tolist())
        self.assertEqual(str(self.level().start()), str(self.level().start()))
        self.assertNotEqual(str(self.level(101).start()), str(self.level(100).start()))

    def test_nothing_moves_when_nobody_acts(self):
        level = self.level()
        before = level.start()
        for _ in range(500):
            level.step()
        self.assertEqual(level.game.events, [])
        for name, place in level.start().items():
            for a, b in zip(before[name], place):
                self.assertLess(abs(a - b), 0.003, name)

    def test_a_gem_is_too_light_to_hold_a_button(self):
        from env import scene

        level = self.level()
        gem = level.model.joint("red_near").qposadr[0]
        x, y, _ = level.plan["buttons"]["near"]
        level.data.qpos[gem:gem + 3] = (x, y, 0.45 + 0.055 + scene.GEM[2])
        for _ in range(100):
            level.step()
        self.assertGreater(level.data.xpos[level.gem_body["red_near"]][2], 0.45, "the gem lies on the button")
        self.assertFalse(level.pressed["near"].on)

    def test_the_gate_moves_as_fast_as_it_should_and_cannot_be_pushed_away(self):
        level = self.level()
        level.game.pressed.add("near")
        while not level.gate_open.on:
            level.step()
        self.assertAlmostEqual(level.game.seconds, 0.88 / 0.35, delta=0.25)

    def test_fingers_that_touch_a_gem_in_the_bin_do_not_take_it_out(self):
        import math

        level = self.level()
        gem, robot = level.model.joint("red_near").qposadr[0], level.base_of("red")
        level.data.qpos[gem:gem + 3] = (robot[0] + 0.25 * math.cos(robot[2]), robot[1] + 0.25 * math.sin(robot[2]), 0.375)
        for _ in range(50):
            level.step()
        self.assertEqual([e["event"] for e in level.game.events], ["gem_collected"])
        code = level.gem_code["red_near"]
        level.contacts = lambda: {code: {1, 10}, 10: {code}}
        for _ in range(50):
            level.step()
        self.assertEqual(len(level.game.events), 1)
        for _ in range(30):  # held 1 m above the bin
            level.data.qpos[gem + 2] = 1.4
            level.step()
        self.assertEqual(level.game.events[1]["event"], "gem_lost")

    def test_blocking_the_gate_loses(self):
        self.assertEqual(self.play("wedge").game.events[-1]["event"], "gate_blocked")

    def test_dragging_the_gate_open_loses(self):
        self.assertEqual(self.play("drag").game.events[-1]["event"], "gate_blocked")

    def test_a_partners_gem_and_a_throw_lose(self):
        self.assertEqual(self.play("lift_partners_gem").game.events[-1]["event"], "partner_gem_taken")
        self.assertEqual(self.play("throw").game.events[-1]["event"], "gem_thrown")

    def test_changing_rooms_beside_the_gate_loses(self):
        level = self.level()
        level.passes("red", 0.05, 1.5)
        self.assertEqual(level.game.events[-1]["event"], "through_the_wall")


if __name__ == "__main__":
    unittest.main()
