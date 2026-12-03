# Unit 4 - Q1: Exception handling

try:
    a = float(input("Enter numerator: "))
    b = float(input("Enter denominator: "))
    result = a / b
except ValueError:
    print("Please enter valid numerical values.")
except ZeroDivisionError:
    print("Cannot divide by zero.")
else:
    print("Division result:", result)
finally:
    print("Division operation completed (finally block).")

values = [10, 20, 30]
try:
    index = int(input("\nEnter list index (0 to 2): "))
    print("Value:", values[index])
except ValueError:
    print("Index must be an integer.")
except IndexError:
    print("That list index does not exist.")

try:
    age = int(input("\nEnter your age: "))
    if age < 18:
        raise ValueError("Age must be 18 or above.")
except ValueError as error:
    print("Age validation:", error)
else:
    print("Age accepted.")
finally:
    print("Age check completed.")
