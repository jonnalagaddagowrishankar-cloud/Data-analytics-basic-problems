# 1. Basic try-except

a = 10
b = 0
try:
    print(10/0)
except:
    print("An error occured")

# 2. Handle ZeroDivisionError
try:
    a = 10
    b = 0
    print(a/b)
except ZeroDivisionError:
    print("Cannot divide by zero")

# 3. Handle ValueError
try:
    number = int(input("Enter the number:",))
    print(number)
except ValueError:
    print("Please enter a valid integer")

# 4. Handle NameError
try:
    name = "Krishna"
    print(name)
except NameError:
    print("Please enter the variable name")

# 5. Handle TypeError
try:
    result = "Python" + 10
    print(result)
except TypeError:
    print("Cannot combine string and integer")

# 6. Handle IndexError
try:
    numbers = [10,20,30,40,50]
    print(numbers[5])
except IndexError:
    print("Index is out of range")

# 7. Handle KeyError
try:
    students = {
        "name":"Ravi",
        "age": 25
    }
    print(students["marks"])
except KeyError:
    print("Key does not exist")

# 8. Multiple except blocks
try:
    a = int(input("Enter a number:",))
    b = int(input("Enter another number:",))
except TypeError:
    print("Enter integers only")

# 9. Use try-except-else
try:
    number = int(input("Enter a number:",))
except TypeError:
    print("Invalid input")
else:
    print("Entered Value:",number)

# 10. Use try-except-finally
try:
    number = 10/0
    print(number)
except ZeroDivisionError:
    print("Division error")
finally:
    print("Program Execution Completed")

# 11. Handle File Not Found Error
try:
    file = open("loops.txt","r")
    print(file.read())
except:
    print("File doesn't Exist")

# 12. Handle multiple exceptions in one except block
try:
    a = int(input("Enter a number:",))
    print(10/a)
except (ZeroDivisionError,TypeError):
    print("Enter only integers or Divisible by zero")

