import unittest
import sys, os; sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from pkg.my_calculations import Calculations

class TestCalculations(unittest.TestCase):
    def not_a_test_sum(self):
        calculation = Calculations(8, 2)
        self.assertEqual(calculation.get_sum(), 10)

    def test_diff(self):
        calculation = Calculations(8, 2)
        self.assertEqual(calculation.get_difference(), 6)

    def test_product(self):
        calculation = Calculations(8, 2)
        self.assertEqual(calculation.get_product(), 16)

    def test_quotient(self):
        calculation = Calculations(8, 2)
        self.assertEqual(calculation.get_quotient(), 4)

if __name__ == '__main__':
    unittest.main()
