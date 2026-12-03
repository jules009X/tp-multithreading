import unittest

import numpy as np

from task import Task


class TestTask(unittest.TestCase):
    def test_resolution(self):
        tache = Task(size=3)
        tache.work()
        np.testing.assert_allclose(tache.a @ tache.x, tache.b)
