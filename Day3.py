# =============================================
# CampusX Python Tutorial - Class 3: Functions + Mini Project
# =============================================
# Notes + Code Examples + Practice Questions + Mini Project
# =============================================

# -----------------------------
# 1. What is a Function?
# -----------------------------
# A function is a block of reusable code that performs a specific task.
# It helps make code modular and avoid repetition.

# Syntax:
# def function_name(parameters):
#     # code to execute
#     return value (optional)

# Example 1: Simple function
def greet():
    print("Hello! Welcome to Python Functions")

greet()  # Calling the function

# Example 2: Function with parameters
def greet_person(name):
    print("Hello", name, "Welcome!")

greet_person("Samra")
greet_person("Ali")

# Example 3: Function with return value
def add(a, b):
    return a + b

result = add(5, 3)
print("Sum is:", result)

# -----------------------------
# 2. Function Types
# -----------------------------
# 1. No input, no return
# 2. Input, no return
# 3. No input, return
# 4. Input and return

# Example 1: No input, no return
def say_hello():
    print("Hello!")

say_hello()

# Example 2: Input, no return
def square(number):
    print(number * number)

square(4)

# Example 3: No input, return
def get_pi():
    return 3.14159

pi_value = get_pi()
print("Pi:", pi_value)

# Example 4: Input and return
def multiply(a, b):
    return a * b

print("Multiply:", multiply(5, 6))

# -----------------------------
# 3. Default & Keyword Arguments
# -----------------------------
def greet_with_msg(name, msg="Good Morning!"):
    print("Hello", name + ",", msg)

greet_with_msg("Samra")                # Default msg
greet_with_msg("Ali", "How are you?") # Custom msg

# Keyword arguments
greet_with_msg(msg="Hi there!", name="Sara")

# -----------------------------
# 4. Variable Scope
# -----------------------------
# Global variables: Accessible everywhere
# Local variables: Accessible only inside function

global_var = 100

def test_scope():
    local_var = 10
    print("Local:", local_var)
    print("Global inside function:", global_var)

test_scope()
print("Global outside:", global_var)
# print(local_var)  # ❌ Error! local_var not accessible here

# -----------------------------
# 5. Mini Project: Simple Calculator
# -----------------------------

# Project: Ask user to select operation, take input numbers, perform operation using functions

# 1. Define functions
def add_numbers(a, b):
    return a + b

def subtract_numbers(a, b):
    return a - b

def multiply_numbers(a, b):
    return a * b

def divide_numbers(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

# 2. Main Program
print("\n=== Simple Calculator ===")
print("Select operation:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

choice = input("Enter choice (1/2/3/4): ")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if choice == "1":
    print("Result:", add_numbers(num1, num2))
elif choice == "2":
    print("Result:", subtract_numbers(num1, num2))
elif choice == "3":
    print("Result:", multiply_numbers(num1, num2))
elif choice == "4":
    print("Result:", divide_numbers(num1, num2))
else:
    print("Invalid choice!")

# -----------------------------
# 6. Practice Questions
# -----------------------------
# Q1: Write a function that takes a name as input and prints a greeting
# Q2: Write a function to find the square of a number and return it
# Q3: Write a function to check if a number is prime
# Q4: Write a function that takes a list and returns the sum of elements
# Q5: Write a function to calculate factorial of a number using loops
# Q6: Write a function to reverse a string
# Q7: Write a mini project: Guess the number game using functions
# Q8: Write a function to check if a string is palindrome

# Example solution for Q4:
def sum_list(lst):
    total = 0
    for i in lst:
        total += i
    return total

numbers = [1, 2, 3, 4, 5]
print("Sum of list:", sum_list(numbers))

# Example solution for Q5:
def factorial(n):
    result = 1
    for i in range(1, n+1):
        result *= i
    return result

print("Factorial of 5:", factorial(5))

# =============================================
# End of Class 3 Notes
# =============================================
