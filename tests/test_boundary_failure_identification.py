from __future__ import print_function
import unittest
from br.boundary_failure_identification import bfi_case_1

class TestBugPartial(unittest.TestCase):
    def test_one_case(self):
        self.assertTrue(bfi_case_1('x', True, 1, 3))
