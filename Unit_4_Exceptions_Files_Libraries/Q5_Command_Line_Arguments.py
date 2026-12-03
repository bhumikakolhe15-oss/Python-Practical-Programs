# Unit 4 - Q5: Command-line arguments
# Run example: python Q5_Command_Line_Arguments.py 12 4 +

import sys

if len(sys.argv) != 4:
    print("Usage: python Q5_Command_Line_Arguments.py <number1> <number2> <operator>")
    print("Example: python Q5_Command_Line_Arguments.py 12 4 +")
    sys.exit(1)

try:
    a = float(sys.argv[1])
    b = float(sys.argv[2])
    operator = sys.argv[3]

    if operator == "+":
        result = a + b
    elif operator == "-":
        result = a - b
    elif operator == "*":
        result = a * b
    elif operator == "/":
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        result = a / b
    else:
        raise ValueError("Operator must be one of +, -, * or /.")

    print(f"Result: {a:g} {operator} {b:g} = {result:g}")

except ValueError as error:
    print("Invalid input:", error)
except ZeroDivisionError as error:
    print("Math error:", error)
