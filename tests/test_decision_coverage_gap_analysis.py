from __future__ import print_function
import unittest
from br.decision_coverage_gap_analysis import dcga_case_1

class TestBugPartial(unittest.TestCase):
    def test_one_case(self):
        self.assertTrue(dcga_case_1('x', True, 1, 3))
