"""The dressed level in the pictures has to move like the level of the trials, and nothing in it may touch anything."""

import gc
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
        told = []
        for build in (scene.build, lambda plan: dress(plan, scanned=False)):
            gc.collect()  # one model at a time, because each is large
            model = build(plan).compile()
            data = mujoco.MjData(model)
            data.qpos[:] = model.qpos0 + np.random.default_rng(1).uniform(-0.3, 0.3, model.nq)
            mujoco.mj_kinematics(model, data)
            touching = bool((model.geom_contype | model.geom_conaffinity).any())
            told.append(([model.joint(i).name for i in range(model.njnt)], [model.camera(i).name for i in range(model.ncam)], data.xpos.copy(), touching))
            del model, data
        played, seen = told
        self.assertEqual(played[:2], seen[:2])
        self.assertLess(np.abs(played[2] - seen[2]).max(), 1e-9)
        self.assertEqual((played[3], seen[3]), (True, False))


if __name__ == "__main__":
    unittest.main()
