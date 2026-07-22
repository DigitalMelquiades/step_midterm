import math
operations_map = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b,
    "//": lambda a, b: a // b,
    "%": lambda a, b: a % b,
    "**": lambda a, b: a ** b,
    "^": lambda a, b: a ** b,
    "pow": lambda a, b: a ** b,
}
operations = set(operations_map.keys()) | {"sqrt", "√"}

def calculator() -> float | None:
    while True:
        try:
            number_one: float = float(input("Enter the first number: "))

            operation: str = input("Enter the operation (+,-,*,/,pow,sqrt,help,quit): ").strip().lower()
            # User input check for exiting the function happens before the validation of the operations, because in other case quit options should've been part of the operations
            if operation in ("quit", "q", "exit"):
                print("Goodbye!")
                return None
            if operation not in operations and operation != 'help':
                raise ValueError("Invalid Operation")
            if operation == 'help':
                print('=' * 11 + ' HELP ' + '=' * 11)
                print("Addition: +")
                print("Subtraction: -")
                print("Multiplication: *")
                print("Division: /")
                print("Whole number Division: //")
                print("Remainder: %")
                print("N in power of M: **,pow,^")
                print("Square root: sqrt,√")
                print("Quit: quit, q, exit")
                print('=' * 28)
                continue
            # I thought this approach better, validating here and making other operations calculations discrete, keeps code cleaner for me
            if operation in ('sqrt','√'):
                if number_one < 0:
                    raise ValueError('Cannot calculate square root of a negative number')
                return math.sqrt(number_one)

            number_two: float = float(input("Enter the second number: "))
            if operation in ('/','//','%') and number_two == 0:
                raise ValueError("Cannot divide by zero")

            return operations_map[operation](number_one, number_two)
        except ValueError as err:
            print(f"[Error] {err}. Please try again")
        except (KeyboardInterrupt, EOFError):
            print("\nGame interrupted. Exiting gracefully...")
            return

if __name__ == '__main__':
    while True:
        result = calculator()

        if result is None:
            break

        print("Result:", result)

        while input("Calculate again? (y/n): ").strip().lower() in ("y", "yes"):
            pass

        print("Goodbye!")