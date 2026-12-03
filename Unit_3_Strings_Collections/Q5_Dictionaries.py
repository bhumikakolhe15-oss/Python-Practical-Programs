# Unit 3 - Q5: Dictionaries and dictionary comprehension

employees = {
    1001: {"name": "Aarav", "department": "IT", "salary": 45000},
    1002: {"name": "Diya", "department": "HR", "salary": 38000},
    1003: {"name": "Kabir", "department": "Finance", "salary": 52000}
}

print("Initial employee records:")
print(employees)

# Add a record
employees[1004] = {"name": "Meera", "department": "IT", "salary": 60000}

# Update a record
employees[1002]["salary"] = 42000

# Display keys, values and key-value pairs
print("\nEmployee IDs:", employees.keys())
print("Employee records:", employees.values())
print("Key-value pairs:", employees.items())

search_id = int(input("\nEnter employee ID to search: "))
if search_id in employees:
    print("Employee found:", employees[search_id])
else:
    print("Employee not found.")

minimum_salary = float(input("Show employees earning above salary: "))
high_earners = {
    emp_id: info for emp_id, info in employees.items()
    if info["salary"] > minimum_salary
}
print("Employees above specified salary:", high_earners)

delete_id = int(input("Enter employee ID to delete (or 0 to skip): "))
if delete_id in employees:
    del employees[delete_id]
    print("Record deleted.")
elif delete_id != 0:
    print("Employee ID not found.")

print("\nFinal employee dictionary:")
for emp_id, info in employees.items():
    print(f"{emp_id}: {info['name']} | {info['department']} | {info['salary']}")
