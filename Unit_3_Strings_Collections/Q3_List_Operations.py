# Unit 3 - Q3: List operations and list comprehension

n = int(input("How many numbers do you want in the list? "))
numbers = [int(input(f"Enter number {i + 1}: ")) for i in range(n)]
print("Original list:", numbers)

position = int(input("Enter zero-based position to insert at: "))
value = int(input("Enter value to insert: "))
numbers.insert(position, value)
print("After insert():", numbers)

remove_value = int(input("Enter a value to remove (if present): "))
if remove_value in numbers:
    numbers.remove(remove_value)
    print("After remove():", numbers)
else:
    print("Value not found; list unchanged.")

numbers.append(99)
print("After append(99):", numbers)
numbers.extend([100, 101])
print("After extend():", numbers)
if numbers:
    popped = numbers.pop()
    print("Popped value:", popped, "| List:", numbers)

ascending = sorted(numbers)
descending = sorted(numbers, reverse=True)
print("Ascending:", ascending)
print("Descending:", descending)
print("Maximum:", max(numbers) if numbers else "Empty list")
print("Minimum:", min(numbers) if numbers else "Empty list")
print("Sum:", sum(numbers))
print("Concatenation:", numbers + [200, 300])
print("Repetition:", numbers * 2)
if numbers:
    print("First element (indexing):", numbers[0])
check = int(input("Enter a number to check membership: "))
print("Membership:", check in numbers)

print("Even numbers:", [x for x in numbers if x % 2 == 0])
print("Odd numbers:", [x for x in numbers if x % 2 != 0])
print("Squares:", [x * x for x in numbers])
numbers.sort()
print("After sort():", numbers)
numbers.reverse()
print("After reverse():", numbers)
