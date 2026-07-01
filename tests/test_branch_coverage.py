from __future__ import print_function
import unittest
from br.branch_coverage import brco_case_1

class TestBugPartial(unittest.TestCase):
    def test_one_case(self):
        self.assertTrue(brco_case_1('x', True, 1, 3))
