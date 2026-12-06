# Student Grade Calender
Marks = 68

if Marks >= 90:
    print("A")
elif Marks >= 80:
    print("B")
elif Marks >= 70:
    print("C")
elif Marks >= 60:
    print("D")
else:
    print("Fail")

# 10. Leap Year Checker
year = 2024
if year % 400 == 0 or year % 4 == 0 and not year % 100 == 0:
    print("Leap Year")
else:
    print("Not Leap Year")

# 11. Age Category
age = 27
if age <= 12:
    print("Child")
elif age <= 19:
    print("Teenager")
elif age <= 59:
    print("Adult")
else:
    print("Senior Citizen")

# Character Checker
char = "="
if char.isupper():
    print("Uppercase")
elif char.islower():
    print("Lowercase")
elif char.isdigit():
    print("Digit")
else:
    print("Special Character")

# Electricity Bill Calculator
units = 150
if units <= 10:
    print("Electricity Bill:",units * 2)
elif units <= 200:
    print("Electricity Bill:", units * 3)
else:
    print("Electricity Bill:", units * 5)

# Triangle Classification
a = 8
b = 6
c = 2

if a == b == c:
    print("Equilateral Triangle")
elif a == b or b == c or c == a:
    print("Isosceles Triangle")
else:
    print("Scalen Triangle")

# Password Strength Checker
password = "v"

if len(password) < 6:
    print("Weak") 
elif len(password) <= 10:
    print("Medium")
else:
    print("Strong")

# Bank Account Balance Checker
balance = 50000
withdrawl = 20000

if withdrawl <= 0:
    print("Invalid Amount")
elif withdrawl > balance:
    print("Insufficient Balance")
else:
    print("Withdrawl Successful")
print("Remaining Balance:", balance - withdrawl)

# Employee Bonus Calculator
experience = 12
if experience < 1:
    print("No bonus")
elif experience <= 3:
    print("5% Bonus")
elif experience <= 6:
    print("10% Bonus")
else:
    print("15% Bonus")

# Number range Checker
number = 45
if number <= 10:
    print("Range 1")
elif number <= 20:
    print("Range 2")
elif number <= 30:
    print("Range 3")
else:
    print("Above Range")

# Shopping Discount Calculator
amount = 5000
if amount < 1000:
    print("Discount", amount * 0/100)
elif amount < 5000:
    print("Discount", amount * 5/100)
elif amount < 10000:
    print("Discount", amount * 10/100)
else:
    print("Discount", amount * 20/100)

# Simple ATM Withdrawl System
balance = 10000
withdrawl = 3000
if withdrawl <= 0:
    print("Invalid Amount")
elif withdrawl > balance:
    print("Insufficient Balance")
else:
    print("Withdrawl Successful")

