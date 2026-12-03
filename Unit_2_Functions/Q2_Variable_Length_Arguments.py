# Unit 2 - Q2: *args, **kwargs and return statement

def student_result(name, *marks, **details):
    total = sum(marks)
    average = total / len(marks) if marks else 0
    highest = max(marks) if marks else 0
    return total, average, highest

name = input("Enter student name: ")
count = int(input("How many subjects? "))
marks = []
for i in range(count):
    marks.append(float(input(f"Enter marks for subject {i + 1}: ")))

roll = input("Enter roll number: ")
student_class = input("Enter class: ")

total, average, highest = student_result(
    name, *marks, roll_number=roll, student_class=student_class
)

print("\n----- STUDENT RESULT -----")
print(f"Name: {name}")
print(f"Roll Number: {roll}")
print(f"Class: {student_class}")
print(f"Marks: {marks}")
print(f"Total Marks: {total:g}")
print(f"Average Marks: {average:.2f}")
print(f"Highest Marks: {highest:g}")
