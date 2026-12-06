# 1. Arithmetic Operations
# Create two integer variables a = 25 and b = 10
a = 25
b = 10
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)

# 2. Data type Identification
a = "Krishna"
b = 150
c = 3.5
d = True

print(type(a))
print(type(b))
print(type(c))
print(type(d))

# 3. Comparision Operators
a = 50
b = 30
print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)

# 4. Even or Odd
num = int(input("Enter the number:"))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")

# 5. Assignment Operators
num = 20
num += 10
num -= 5
num *= 2
num /= 5
print(num) 

# 6. String Operations
first_name = "Python"
last_name = "Programming"
result = first_name + " " + last_name
print(result)
print("P" in first_name)
print("Java" not in first_name)

# 7. Logical Operators
age = 22
salary = 25000
print(age >= 18 and salary > 20000)
print(age > 18 or salary > 50000)
print(not age < 18)

# 8. List Operators
number = [10, 20, 30, 40, 50]
print(30 in number)
print(60 not in number)
print(len(number))
print(sum(number))
print(max(number))
print(min(number))

# 9. Tuple Operations
t1 = (10,20,30)
t2 = (40,50,60)
t = t1+t2
print(t)
print(20 in t1)
print(t1 == t2)
print(len(t))

# 10. Set Operations
A = {10,20,30,40}
B = {30,40,50,60}
print(A | B)
print(A & B)
print(A - B)
print(20 in A)
print(70 not in A)

# 11. Dictionary Operations
student = {
    "name":"Rahul",
    "age": 21,
    "marks":85 
}
print(student)
print(student["name"])
student["marks"] = 95
print(student)
student["city"] = "Hyderabad"
print(student)
student["gender"] = "male"
print(student)

# 12. Identity Operators
a = [10,20,30]
b = a
c = [10,20,30]
print(a is b)
print(a is c)
print(a is not c)
print(a == c)

# 13. Student Eligibility
name = input("Enter name:")
age = int(input("Enter age:"))
Mathematics_marks = int(input("Enter Mathematics marks:"))
Science_marks = int(input("Enter Science marks:")) 
print(age >= 18)
print(Mathematics_marks >= 40)
print(Science_marks >= 40)

# 14. Shopping Cart Calculation
cart = {
    "laptop":50000,
    "mouse":500,
    "keyboard":1500
}
total_price = cart["laptop"] + cart["mouse"] + cart["keyboard"]
print(total_price)
discount = 2000
final_bill = total_price - discount
print(final_bill)
print(final_bill > 40000)
print("laptop" in cart)

# 15. Bank Account Management
balance  = 10000
print("Balance:",balance)
Deposit = 5000
balance += Deposit
print("Deposit:",balance)
Withdrawl = 2000
balance -= Withdrawl
print("Withdrawl:",balance)
balance = balance * 5/100
print("Interest:",balance)
print(balance > 10000)
print(Withdrawl <= balance)

# 16. Employee Salary Calculation
employee = {
    "name": "Ravi",
    "basic_salary":30000,
    "bonus":5000,
    "deduction":2000
}
total_salary = employee["basic_salary"] + employee["bonus"]
net_salary = employee["basic_salary"] + employee["bonus"] + employee["deduction"]
print(net_salary > 30000)
print(total_salary)
print(net_salary)

# 17. Product Inventory Management
inventory = {
    "laptop":10,
    "mobile":20,
    "tablet":5
}
inventory["laptop"] += 5
inventory["mobile"] -= 3
print(inventory)
print(inventory["laptop"] > 10)
print("mobile" in inventory)
print("watch" in inventory)

# 18. User Login Validation
username = "admin"
password = "python123"

entered_username = "admin"
entered_password = "python123"

print(username == entered_username)
print(password == entered_password)
if username == entered_username and password == entered_password:
    print("Login Successful")
else:
    print("Invalid Credentials")

# 19. Student Marks and Grade Calculator
marks = [85,90,75,60,95]
total_marks = sum(marks)
print(total_marks)
print(len(marks))
average = total_marks / len(marks)
print(average)
print(max(marks))
print(min(marks))

# 20. Online Shopping Eligibility System
customer = {
    "name": "Ramesh",
    "age": 25,
    "membership": "Gold",
    "purchase amount": 5000
}
print(customer["age"] > 18)
print(customer["membership"] == "Gold")
print(customer["purchase amount"] >= 3000)
if customer["membership"] == "Gold" and customer["purchase amount"] > 3000:
    customer["purchase amount"] *= 20/100
    print("purchase amount:",customer["purchase amount"])
else:
    customer["purchase amount"] *= 5/100
    print("purchase amount:",customer["purchase amount"])
