# Unit 4 - Q2: Write, read and append student.txt
from pathlib import Path

file_path = Path(__file__).with_name("student.txt")

# Write mode creates a new file or replaces existing contents
with open(file_path, "w", encoding="utf-8") as file:
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    file.write(f"Name: {name}, Roll Number: {roll}\n")

print("\nComplete file contents after writing:")
with open(file_path, "r", encoding="utf-8") as file:
    print(file.read())

# Append mode adds a record without deleting existing contents
with open(file_path, "a", encoding="utf-8") as file:
    extra_name = input("Enter another student name to append: ")
    extra_roll = input("Enter roll number: ")
    file.write(f"Name: {extra_name}, Roll Number: {extra_roll}\n")

print("\nReading file line by line:")
file = open(file_path, "r", encoding="utf-8")
for line in file:
    print(line, end="")
file.close()
print("\nFile closed:", file.closed)
