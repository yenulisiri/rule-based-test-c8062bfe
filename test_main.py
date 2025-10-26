import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
import math
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add(self):
        self.assertEqual(self.calculator.add(5.0, 3.0), 8.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_subtract(self):
        self.assertEqual(self.calculator.subtract(5.0, 3.0), 2.0)
        self.assertEqual(self.calculator.getResult(), 2.0)

    def test_multiply(self):
        self.assertEqual(self.calculator.multiply(5.0, 3.0), 15.0)
        self.assertEqual(self.calculator.getResult(), 15.0)

    def test_divide(self):
        self.assertEqual(self.calculator.divide(10.0, 2.0), 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_by_zero(self):
        self.assertTrue(math.isnan(self.calculator.divide(10.0, 0.0)))
        self.assertTrue(math.isnan(self.calculator.getResult()))

    def test_getResult(self):
        self.calculator.add(5.0, 3.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_clear(self):
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            self.calculator.add(5.0, 3.0)
            self.calculator.clear()
            self.assertEqual(self.calculator.getResult(), 0.0)
            self.assertIn("Calculator state cleared", mock_stdout.getvalue())

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI()
        self.ui.calculator = self.calculator

    @patch('builtins.input', side_effect=['1', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_add_then_clear_then_exit(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("Welcome to the Python Calculator Application!", output)
        self.assertIn("Enter first number: ", output)
        self.assertIn("Enter second number: ", output)
        self.assertIn("10.0 + 5.0 = 15.00", output)
        self.assertIn("Calculator state has been cleared.", output)
        self.assertIn("Exiting application. Goodbye!", output)

    @patch('builtins.input', side_effect=['2', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_subtract_then_exit(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("10.0 - 5.0 = 5.00", output)
        self.assertIn("Exiting application. Goodbye!", output)

    @patch('builtins.input', side_effect=['3', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_multiply_then_exit(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("10.0 * 5.0 = 50.00", output)
        self.assertIn("Exiting application. Goodbye!", output)

    @patch('builtins.input', side_effect=['4', '10', '2', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_divide_then_exit(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("10.0 / 2.0 = 5.00", output)
        self.assertIn("Exiting application. Goodbye!", output)
    
    @patch('builtins.input', side_effect=['4', '10', '0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_divide_by_zero_then_exit(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("Operation failed. 10.0 / 0.0 resulted in an error.", output)
        self.assertIn("Current stored result remains: 0.00", output)
        self.assertIn("Exiting application. Goodbye!", output)

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_invalid_choice_then_exit(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("Invalid choice. Please enter a number between 1 and 6.", output)
        self.assertIn("Exiting application. Goodbye!", output)

    @patch('builtins.input', side_effect=['1', 'abc', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_invalid_number_input(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("Invalid input. Please enter a valid floating-point number (e.g., 10.5).", output)
        self.assertIn("10.0 + 5.0 = 15.00", output)
        self.assertIn("Exiting application. Goodbye!", output)

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_clear_then_exit(self, mock_stdout, mock_input):
        self.ui.calculator.add(10.0, 5.0)
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("Calculator state has been cleared.", output)
        self.assertIn("Exiting application. Goodbye!", output)