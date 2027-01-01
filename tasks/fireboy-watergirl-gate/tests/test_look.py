"""The dressed level in the pictures has to move like the level of the trials, and nothing in it may touch anything."""

import unittest

try:
    import mujoco
    import numpy as np
except ImportError:
    mujoco = None


@unittest.skipIf(mujoco is None, "needs MuJoCo")
class TestLook(unittest.TestCase):
    def test_the_dressed_level_is_the_same_level(self):
        from env import layout as lay
        from env import scene
        from look.temple import dress

        plan = lay.layout_of(300)
        played, seen = scene.build(plan).compile(), dress(plan, scanned=False).compile()
        self.assertEqual([played.joint(i).name for i in range(played.njnt)], [seen.joint(i).name for i in range(seen.njnt)])
        self.assertEqual([played.camera(i).name for i in range(played.ncam)], [seen.camera(i).name for i in range(seen.ncam)])
        self.assertFalse((seen.geom_contype | seen.geom_conaffinity).any())
        dice, places = np.random.default_rng(1), []
        qpos = played.qpos0 + dice.uniform(-0.3, 0.3, played.nq)
        for model in (played, seen):
            data = mujoco.MjData(model)
            data.qpos[:] = qpos
            mujoco.mj_kinematics(model, data)
            places.append(data.xpos.copy())
        self.assertLess(np.abs(places[0] - places[1]).max(), 1e-9)


if __name__ == "__main__":
    unittest.main()
