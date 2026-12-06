print(5 * 5)
print(8 * 8)
print(12 * 12)

def square(number):
    i = number * number
    return i

print(square(3))

def cube(number):
   i = number * number * number
   return i

print(cube(3))


def greet():
    print('Hello!')

greet()

numbers = [10, 20, 30, 40]
print(len(numbers))
print(sum(numbers))
print(max(numbers))
print(min(numbers))

def sum(a, b):
    add = a + b
    return(add)

print(sum(1, 2))

def greet():
    print("Hello World!")

greet()

def greet(name):
    print("Hello", name)

greet('World!')

def decimal():
    return 3.145667

print(decimal())

def multiply(a, b):
    return(a * b)

print(multiply(1, 3))

def square(x):
    x = x * x
    return x

print(square(3))

square = lambda x: x *x
print(square(5))

numbers = [1, 2, 3, 4]
squares = list(map(lambda x: x *x, numbers))

numbers = [1, 2, 3, 4, 5]
squares = []
for n in numbers:
    squares.append(n**2)
print(squares)
