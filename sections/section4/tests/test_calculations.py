import unittest
import sys, os; sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from pkg.my_calculations import Calculations

class TestCalculations(unittest.TestCase):
    def setUp(self):
        self.calculation = Calculations(8, 2)

    def test_sum(self):
        self.assertEqual(self.calculation.get_sum(), 10)

    def test_diff(self):
        self.assertEqual(self.calculation.get_difference(), 6)

    def test_product(self):
        self.assertEqual(self.calculation.get_product(), 16)

    def test_quotient(self):
        self.assertEqual(self.calculation.get_quotient(), 4)

if __name__ == '__main__':
    unittest.main()
