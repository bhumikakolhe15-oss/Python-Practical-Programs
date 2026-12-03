# Unit 4 - Q4: math, random and datetime standard libraries

import math
import random
from datetime import datetime, date

number = float(input("Enter a non-negative number for math operations: "))
if number >= 0:
    print("\nMATH MODULE")
    print("Square root:", math.sqrt(number))
    print("Ceiling:", math.ceil(number))
    print("Floor:", math.floor(number))
else:
    print("Square root requires a non-negative number.")

integer = int(input("Enter a non-negative integer for factorial: "))
if integer >= 0:
    print("Factorial:", math.factorial(integer))
else:
    print("Factorial is not defined for negative integers.")

base = float(input("Enter base for power: "))
exponent = float(input("Enter exponent: "))
print("Power:", math.pow(base, exponent))

print("\nRANDOM MODULE")
print("Random integer (1 to 100):", random.randint(1, 100))
colours = ["red", "green", "blue", "yellow"]
print("Random selected colour:", random.choice(colours))
random.shuffle(colours)
print("Shuffled list:", colours)

print("\nDATETIME MODULE")
now = datetime.now()
print("Current date and time:", now.strftime("%d-%m-%Y %H:%M:%S"))
print("Day:", now.day, "Month:", now.month, "Year:", now.year)

date1 = date.fromisoformat(input("Enter first date (YYYY-MM-DD): "))
date2 = date.fromisoformat(input("Enter second date (YYYY-MM-DD): "))
print("Difference between dates:", abs((date2 - date1).days), "days")
