num = [1,2,3,4,5,6,7,8,9,10]
n = len(num)
for i in range(n):
    if i % 2 == 0:
        print("Even",i)
    else:
        print("Odd",i)

# Print all the numbers in a list that are even.
num = [1,2,3,4,5,6,7,8,9,10]
n = len(num)
for i in range(n):
    if num[i] % 2 == 0:
        print("Even", num[i])

# Print all the numbers in a list that are odd.
for i in range(n):
    if num[i] % 2 != 0:
        print("Odd:", num[i])

# Print whether each number in a list is positive or negative
for i in range(n):
    if num[i] > 0:
        print("Positive:",num[i])
    elif num[i] < 0:
        print("Negative:",num[i])
    else:
        print("Zero:",num[i] )

# Print whether each number is greater than 50 or not
num1 = [10,20,30,40,50,60,70,80,90]
m = len(num1) 
for i in range(m):
    if num1[i] > 50:
        print(num1[i],"is Greater than 50")
    else:
        print(num1[i],"is Not Greater than 50")

# Print numbers that are divisible by 5
num2 = [12,20,13,24,30,15,23,39]
l = len(num2)
for i in range(l):
    if num2[i] % 5 == 0:
        print(num2[i])

# Print numbers that are divisible by 3
for i in range(l):
    if num2[i] % 3 == 0:
        print(num2[i])

# Print whether each number is zero or non zero
for i in range(l):
    if num2[i] == 0:
        print(num2[i],"Zero")
    else:
        print(num2[i],"Non Zero")

# Print numbers that are greater than 10 and less than 50
for i in range(m):
    if num1[i] > 10 and num1[i] < 50:
        print(num1[i])

# Print whether each number is a single digit or double digit
num3 = [1,5,8,10,4,12,16,8,13,2]
a = len(num3)
for i in range(a):
    if num3[i] >= 0 and num3[i] <= 9:
        print(num3[i],"Single Digit")
    else:
        print(num3[i],"Double Digit") 

# Print whether each number is divisible by 2 or not
for i in range(a):
    if num3[i] % 2 == 0:
        print(num3[i])

# Print whether each number is positive even, positive odd, negative even or negative odd
numb = [12,-15,0,24,35,60,7,-8,100,77]
b = len(numb)
for i in range(b):
    if numb[i] >= 0 and numb[i] % 2 == 0:
        print(numb[i],"Positive even")
    elif numb[i] >= 0 and numb[i] % 2 != 0:
        print(numb[i],"Positive Odd")
    elif numb[i] <= 0 and numb[i] % 2 == 0:
        print(numb[i],"Negative even")
    else:
        print(num[i],"Negative Odd") 

# Categorize numbers as small(< 10), medium(10-50) or large(> 50)
for i in range(b):
    if numb[i] < 10:
        print("Small")
    elif numb[i] >= 10 and numb[i] <= 50:
        print("Medium")
    else:
        print("Large")

# Print whether each number is divisible by both 2 & 3
for i in range(b):
    if numb[i] % 2 == 0 and numb[i] % 3 == 0:
        print("Divisible")
    else:
        print("Non-Divisible")

# Print whether each number is divisible by 3, 5, divisible by both or neither
for i in range(b):
    if numb[i] % 3 == 0:
        print(numb[i])
    elif numb[i] % 5 == 0:
        print(numb[i])
    elif numb[i] % 3 == 0 and numb[i] % 5 == 0:
        print(numb[i])
    else:
        print(numb[i],"Neither")

# Categorize marks: Fail(below 35), Pass(35-49), First class(50-74), Distinction(75-100)
for i in range(b):
    if numb[i] < 35:
        print("Fail")
    elif numb[i]>= 35 and numb[i] <= 49:
        print("Pass")
    elif numb[i] >= 50 and numb[i] <= 74:
        print("First Class")
    else:
        print("Distinction") 

# Print whether each number is one-digit,two-digit or three-digit
for i in range(b):
    if numb[i] < 10:
        print("One-Digit")
    elif numb[i] >= 10 and numb[i] <= 99:
        print("Two-Digit")
    else:
        print("Three-Digit")

# Print whether each number is a multiple of 2,3,or 5,or none of them
for i in range(b):
    if numb[i] % 2 == 0:
        print(numb[i])
    elif numb[i] % 3 == 0:
        print(numb[i])
    elif numb[i] % 5 == 0:
        print(numb[i])
    else:
        print(numb[i],"Neither")

# Print whether each number lies outside the range 20-80 or inside it
for i in range(b):
    if numb[i] >= 20 and numb[i] <= 80:
        print(numb[i],"Inside")
    else:
        print(numb[i],"Outside")

# Print whether each number is the smallest category (below 25), middle (25-75) or high (above 75)
for i in range(b):
    if numb[i] < 25:
        print(numb[i],"Smallest")
    elif numb[i] >= 25 and numb[i] <= 75:
        print(numb[i],'Middle')
    else:
        print(numb[i],"High")

# Print whether each number is divisible by 7, divisible by 11, divisible by both or neither
for i in range(b):
    if numb[i] % 7 == 0 and numb[i] % 11 == 0:
        print(numb[i],"Both")
    elif numb[i] % 11 == 0:
        print(numb[i],"Divisible by 11")
    elif numb[i] % 7 == 0:
        print(numb[i],"Divisible by 7")
    else:
        print(numb[i],"Neither")

# Print numbers that are divisible by 2 and 3 but not divisible by 5
number = [12,15,20,24,30,35,45,60,75,100,-12,-25,0,101,144]
c = len(number)
for i in range(c):
    if number[i] % 2 == 0 and number[i] % 3 == 0 and number[i] % 5 != 0:
        print(number[i])

# Print numbers that are positive, even and greater than 20
for i in range(c):
    if number[i] % 2 == 0 and number[i] > 0 and number[i] > 20:
        print(number[i])

# Categorize numbers as positive even, positive odd, negative odd, negative even or zero
for i in range(c):
    if number[i] > 0 and number[i] % 2 == 0:
        print(number[i],"Positive even")
    elif number[i] > 0 and number[i] % 2 != 0:
        print(number[i],"Positive Odd")
    elif number[i] < 0 and number[i] % 2 != 0:
        print(number[i],"Negative Odd")
    elif number[i] < 0 and number[i] % 2 == 0:
        print(number[i],"Negative Even")
    else:
        print(number[i],"Zero")

# Print numbers that are divisible by either 3 or 5, but not both
for i in range(c):
    if number[i] % 3 != 0 and number[i] % 5 != 0:
        print(number[i],"Neither")
    elif number[i] % 3 == 0:
        print(number[i],"By 3")
    else:
        print(number[i],"by 5")

# Categorize marks as Fail, Third class, Second class, First Class or Distinction. Use your own reasonable mark ranges
for i in range(c):
    if number[i] < 30:
        print(number[i],"FAIL")
    elif number[i] < 50:
        print(number[i],"Third class")
    elif number[i] < 75:
        print(number[i],"Second Class")
    elif number[i] < 90:
        print(number[i],"First Class")
    else:
        print(number[i],"Distinction")

# Print whether each number is multiple of 4 and 6, a multiple of only 4, a multiple of only 6, or neither
for i in range(c):
    if number[i] % 4 == 0 and number[i] % 6 == 0:
        print(number[i],"multiple of 4 and 6")
    elif number[i] % 4 == 0:
        print(number[i],"multiple of only 4")
    elif number[i] % 6 == 0:
        print(number[i],"multiple of only 6")
    else:
        print(number[i],"Neither")

#27.  Print numbers that are two digit even numbers, two digit odd numbers, or not two digit numbers
number = [12,15,20,24,30,35,45,60,75,100,-12,-25,0,101,144]
for i in range(c):
    if number[i] > 9 and number[i] % 2 == 0:
        print(number[i],"Two Digit Even Numbers")
    elif number[i] > 9 and number[i] % 2 != 0:
        print(number[i],"Two Digit Odd Numbers")
    else:
        print(number[i],"Not Two digit")

# 28. Categorize ages as Child (below 13), Teenager (13-19), Adult (20-59), or senior citizen (60 & above)
for i in range(c):
    if number[i] < 13:
        print(number[i],"Child")
    elif number[i] >= 13 and number[i] <= 19:
        print(number[i],"Teenager")
    elif number[i] >= 20 and number[i] <= 59:
        print(number[i],"Adult")
    else:
        print(number[i],"Senior Citizen")

# 30. Categorize each number into five groups:
# Negative even, Negative Odd, Zero, Positive Even, Positive Odd, Greater than 100, between 1 and 100 or below -100 where applicable
for i in range(c):
    if number[i] < 0 and number[i] % 2 == 0:
        print(number[i],"Negative Even")
    elif number[i] < 0 and number[i] % 2 != 0:
        print(number[i],"Negative Odd")
    elif number[i] > 0 and number[i] % 2 == 0:
        print(number[i],"Positive Even")
    elif number[i] > 0 and number[i] % 2 != 0:
        print(number[i],"Positive Odd")
    elif number[i] >= 1 and number[i] <= 100:
        print(number[i],"Between 1 and 100")
    elif number[i] == 0:
        print(number[i],"Zero")
    else:
        print(number[i],"Below -100")