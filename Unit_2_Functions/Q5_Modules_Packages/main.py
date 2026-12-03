# Unit 2 - Q5: User-defined modules and packages
import arithmetic  # Import entire module
from arithmetic import add, subtract  # Import selected functions
from student import show_details, calculate_result

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("\nUsing complete arithmetic module:")
print("Addition:", arithmetic.add(a, b))
print("Subtraction:", arithmetic.subtract(a, b))
print("Multiplication:", arithmetic.multiply(a, b))
print("Division:", arithmetic.divide(a, b))

print("\nUsing selected imported functions:")
print("Addition:", add(a, b))
print("Subtraction:", subtract(a, b))

name = input("\nEnter student name: ")
roll = input("Enter roll number: ")
student_class = input("Enter class: ")
count = int(input("How many subject marks? "))
marks = [float(input(f"Marks for subject {i + 1}: ")) for i in range(count)]

show_details(name, roll, student_class)
total, average = calculate_result(marks)
print("Total:", total)
print(f"Average: {average:.2f}")
