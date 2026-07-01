from __future__ import print_function
import unittest
from br.boolean_accuracy_check import bac_case_1

class TestBugPartial(unittest.TestCase):
    def test_one_case(self):
        self.assertTrue(bac_case_1('x', True, 1, 3))
