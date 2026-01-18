# =============================================
# CampusX Python Tutorial - Class 1: Fundamentals
# =============================================
# Notes + Code Examples + Practice Questions
# =============================================

# -----------------------------
# 1. What is Python?
# -----------------------------
# Python is a high-level, interpreted programming language.
# It is easy to learn, readable, and widely used in web development,
# data science, automation, AI, and more.

# -----------------------------
# 2. Printing to the screen
# -----------------------------
print("Hello, World!")  # Prints text to the console
print(5 + 3)            # Prints the result of a calculation
print("Sum of 5 and 3 is", 5 + 3)

# -----------------------------
# 3. Variables
# -----------------------------
# Variables store data in memory
name = "Samra"
age = 20
pi = 3.14159

print(name)
print(age)
print(pi)

# -----------------------------
# 4. Data Types
# -----------------------------
# Common types:
# - int : integer numbers
# - float : decimal numbers
# - str : string/text
# - bool : True / False

number = 10          # int
decimal_number = 2.5 # float
text = "Python"      # str
is_fun = True        # bool

# Type checking
print(type(number))  # <class 'int'>
print(type(text))    # <class 'str'>

# -----------------------------
# 5. Basic Operations
# -----------------------------
# Arithmetic: +, -, *, /, //, %, **
a = 10
b = 3

print("Add:", a + b)       # 13
print("Subtract:", a - b)  # 7
print("Multiply:", a * b)  # 30
print("Divide:", a / b)    # 3.3333
print("Floor Div:", a // b)# 3
print("Modulus:", a % b)   # 1
print("Exponent:", a ** b) # 1000

# -----------------------------
# 6. Comments
# -----------------------------
# Single line comment: use #
# Multi-line comment:
"""
This is a multi-line comment
using triple quotes
"""

# -----------------------------
# 7. Input from user
# -----------------------------
# input() reads text from the user
user_name = input("Enter your name: ")
user_age = input("Enter your age: ")

print("Hello", user_name, "you are", user_age, "years old.")

# -----------------------------
# 8. Type Conversion
# -----------------------------
# input() always returns string, convert to int/float if needed
age = int(input("Enter your age: "))
height = float(input("Enter your height in meters: "))

print("Next year you will be", age + 1)

# -----------------------------
# 9. String Operations
# -----------------------------
greeting = "Hello"
name = "Samra"

# Concatenation
print(greeting + " " + name)

# Repetition
print("Hi! " * 3)

# Length of string
print(len(name))  # 5

# Indexing
print(name[0])    # 'S'
print(name[-1])   # 'a'

# -----------------------------
# 10. Practice Questions
# -----------------------------
# 1. Print your name and age in one sentence using variables.
# 2. Ask the user for two numbers and print their sum, difference, and product.
# 3. Create a variable for your city and print its first and last character.
# 4. Ask the user for a number and check if it is even or odd.
# 5. Repeat a word 5 times using the '*' operator.
# 6. Convert a string input from the user to an integer and add 10 to it.

# Example solution for Q4:
num = int(input("Enter a number to check even/odd: "))
if num % 2 == 0:
    print(num, "is even")
else:
    print(num, "is odd")

# =============================================
# End of Class 1 Notes
# =============================================
