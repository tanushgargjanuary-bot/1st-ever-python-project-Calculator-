import importlib.machinery
import importlib.util
from pathlib import Path
import unittest


path = Path(__file__).parents[1] / "Calculator Code"
loader = importlib.machinery.SourceFileLoader("calculator", str(path))
spec = importlib.util.spec_from_loader(loader.name, loader)
calculator = importlib.util.module_from_spec(spec)
loader.exec_module(calculator)


class CalculatorTests(unittest.TestCase):
    def test_arithmetic_operations(self):
        self.assertEqual(calculator.calculate("+", 8, 2), ("The Total is", 10))
        self.assertEqual(calculator.calculate("-", 8, 2), ("The Difference is", 6))
        self.assertEqual(calculator.calculate("*", 8, 2), ("The Product is", 16))

    def test_division_returns_quotient_and_remainder(self):
        self.assertEqual(calculator.calculate("/", 8, 3), (3, (8 / 3, 2)))

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculator.calculate("/", 8, 0)

    def test_unknown_operator(self):
        with self.assertRaises(ValueError):
            calculator.calculate("%", 8, 2)


if __name__ == "__main__":
    unittest.main()
