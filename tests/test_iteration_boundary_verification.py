from __future__ import print_function
import unittest
from br.iteration_boundary_verification import ibv_case_1

class TestBugPartial(unittest.TestCase):
    def test_one_case(self):
        self.assertTrue(ibv_case_1('x', True, 1, 3))
