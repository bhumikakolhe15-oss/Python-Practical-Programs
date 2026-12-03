# Unit 2 - Q4: Scope, lifetime and lambda functions

global_count = 10  # Global variable

def demonstrate_scope():
    local_message = "I am a local variable"
    print("Inside function - global_count:", global_count)
    print("Inside function - local_message:", local_message)

def change_global():
    global global_count
    global_count += 5
    print("Updated global_count inside function:", global_count)

print("Before function call, global_count:", global_count)
demonstrate_scope()
change_global()
print("After function call, global_count:", global_count)
print("The local variable exists only while demonstrate_scope() is executing.")

# Lambda functions
square = lambda x: x * x
cube = lambda x: x ** 3
maximum = lambda a, b: a if a > b else b
addition = lambda a, b: a + b

x = float(input("\nEnter a number for square and cube: "))
a = float(input("Enter first number for maximum and addition: "))
b = float(input("Enter second number: "))

print("Square:", square(x))
print("Cube:", cube(x))
print("Maximum:", maximum(a, b))
print("Addition:", addition(a, b))
