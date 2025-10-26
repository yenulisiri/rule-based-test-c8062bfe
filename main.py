class Calculator:
    def __init__(self, result: float=0.0):
        self.result = result
    def __init__(self) -> None:
        self.result = 0.0
        print("Calculator initialized. Current result: 0.0")
    def add(self, a: float, b: float) -> float:
        self.result = a + b
        return self.result
    def subtract(self, a: float, b: float) -> float:
        self.result = a - b
        return self.result
    def multiply(self, a: float, b: float) -> float:
        self.result = a * b
        return self.result
    def divide(self, a: float, b: float) -> float:
        if b == 0:
            return float('nan') 
        self.result = a / b
        return self.result
    def getResult(self) -> float:
        return self.result
    def clear(self) -> None:
        self.result = 0.0
        print("Calculator state cleared. Result reset to 0.0")

class CalculatorUI:
    def __init__(self, calculator: Calculator=None, 1=None):
        self.calculator = calculator
        self.1 = 1
    def __init__(self) -> None:
        self.calculator = Calculator()
        print("CalculatorUI initialized.")
    def start(self) -> None:
        print("Welcome to the Python Calculator Application!")
        running = True
        while running:
            self.showMenu()
            choice = input("Enter your choice (1-6): ").strip()
            if choice == '6':
                running = False
                print("Exiting application. Goodbye!")
            elif choice == '5':
                self.calculator.clear()
                print("Calculator state has been cleared.")
            elif choice in ['1', '2', '3', '4']:
                self.performCalculation(choice)
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")
            print("--- End of Operation ---") # Provide immediate feedback and separation
    def showMenu(self) -> None:
        print("\\n--- Calculator Menu ---")
        print(f"Current Result: {self.calculator.getResult():.2f}")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Clear")
        print("6. Exit")
        print("-----------------------")
    def getNumberInput(self, prompt: str) -> float:
        while True:
            try:
                value = float(input(prompt))
                return value
            except ValueError:
                print("Invalid input. Please enter a valid floating-point number (e.g., 10.5).")
    def performCalculation(self, choice: str) -> None:
        num1 = self.getNumberInput("Enter first number: ")
        num2 = self.getNumberInput("Enter second number: ")
        result = None
        operation_symbol = ""
        if choice == '1':
            operation_symbol = "+"
            result = self.calculator.add(num1, num2)
        elif choice == '2':
            operation_symbol = "-"
            result = self.calculator.subtract(num1, num2)
        elif choice == '3':
            operation_symbol = "*"
            result = self.calculator.multiply(num1, num2)
        elif choice == '4':
            operation_symbol = "/"
            result = self.calculator.divide(num1, num2)
        if result is not None and not (isinstance(result, float) and result != result): # result != result is a common NaN check
            print(f"{num1} {operation_symbol} {num2} = {result:.2f}")
        else: # This covers the NaN case from division by zero
            print(f"Operation failed. {num1} {operation_symbol} {num2} resulted in an error.")
            print(f"Current stored result remains: {self.calculator.getResult():.2f}")

if __name__ == "__main__":
    calculator = Calculator()
    try:
        calculator_ui = CalculatorUI(calculator)
    except TypeError:
        calculator_ui = CalculatorUI()
    if hasattr(calculator_ui, 'calculator') and getattr(calculator_ui, 'calculator', None) is None:
        setattr(calculator_ui, 'calculator', calculator)
    if hasattr(calculator_ui, 'start') and callable(getattr(calculator_ui, 'start')):
        calculator_ui.start()

