from __future__ import print_function
import unittest
from br.branch_misdirection_discovery import bmd_case_1

class TestBugPartial(unittest.TestCase):
    def test_one_case(self):
        self.assertTrue(bmd_case_1('x', True, 1, 3))
