import unittest
import sys, os; sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from pkg.my_calculations import Calculations

class TestCalculations(unittest.TestCase):
    def test_diff(self):
        calculation = Calculations(8, 2)
        self.assertEqual(calculation.get_difference(), 6)

if __name__ == '__main__':
    unittest.main()
