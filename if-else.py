# =============================================
# CampusX Python Tutorial - Class 2: If/Else & Loops
# =============================================
# Notes + Code Examples + Practice Questions
# =============================================

# -----------------------------
# 1. Conditional Statements (if / else / elif)
# -----------------------------
# Used to make decisions in Python

# Syntax:
# if condition:
#     # code executes if condition is True
# elif another_condition:
#     # executes if first False and this True
# else:
#     # executes if all above False

# Example 1: Check age for voting
age = 20

if age >= 18:
    print("You can vote!")
else:
    print("You cannot vote yet.")

# Example 2: Grade based on marks
marks = 85

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Grade F")

# -----------------------------
# 2. Comparison Operators
# -----------------------------
# Used in conditions
# ==  : equals
# !=  : not equals
# >   : greater than
# <   : less than
# >=  : greater than or equal
# <=  : less than or equal

x = 10
y = 5

print(x > y)   # True
print(x == y)  # False
print(x != y)  # True

# -----------------------------
# 3. Logical Operators
# -----------------------------
# Combine multiple conditions
# and : True if both True
# or  : True if any True
# not : reverse the boolean

a = 10
b = 20
c = 5

if a > b and a > c:
    print("a is the greatest")
elif a > b or a > c:
    print("a is greater than at least one")
if not a > b:
    print("a is not greater than b")

# -----------------------------
# 4. Loops
# -----------------------------
# Loops repeat code multiple times

# 4a. while loop
# Syntax:
# while condition:
#     # code to repeat

i = 1
while i <= 5:
    print("While loop iteration:", i)
    i += 1  # increment to avoid infinite loop

# 4b. for loop
# Syntax:
# for variable in iterable:
#     # code to repeat

# Example: print numbers 1 to 5
for i in range(1, 6):
    print("For loop iteration:", i)

# Example: iterate over a list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print("Fruit:", fruit)

# -----------------------------
# 5. Nested Loops and Nested If
# -----------------------------
# Loops inside loops / if inside if

# Nested if
num = 15
if num > 10:
    if num % 2 == 0:
        print(num, "is greater than 10 and even")
    else:
        print(num, "is greater than 10 and odd")

# Nested for loop
for i in range(1, 4):
    for j in range(1, 4):
        print(i, "*", j, "=", i*j)

# -----------------------------
# 6. Break and Continue
# -----------------------------
# break : exit loop immediately
# continue : skip current iteration

# Example break
for i in range(1, 6):
    if i == 4:
        break
    print("Break example:", i)

# Example continue
for i in range(1, 6):
    if i == 3:
        continue
    print("Continue example:", i)

# -----------------------------
# 7. Practice Questions
# -----------------------------

# Q1: Ask user for a number and check if it is positive, negative, or zero
# Q2: Ask user for marks and print grade A/B/C/F using if/elif/else
# Q3: Print all even numbers from 1 to 20 using for loop
# Q4: Print multiplication table of a number entered by user using for loop
# Q5: Use while loop to print numbers from 10 down to 1
# Q6: Ask user for a password and give 3 attempts using while loop, break if correct
# Q7: Print a pattern using nested loops, e.g., a 3x3 star pattern

# Example solution for Q3:
print("\nEven numbers 1 to 20:")
for i in range(1, 21):
    if i % 2 == 0:
        print(i, end=" ")
print()

# Example solution for Q5:
print("\nCountdown 10 to 1:")
i = 10
while i >= 1:
    print(i, end=" ")
    i -= 1
print()

# =============================================
# End of Class 2 Notes
# =============================================
