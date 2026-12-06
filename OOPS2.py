from OOPS1 import Parent
class Child(Parent):
    def show(self):
        print("This is my first practice question")

a = Child()
a.display()
a.show()

from OOPS1 import Animal
class Dog(Animal):
    def show1(self):
        print("Dog is a domestic animal")

b = Dog()
b.display1()
b.show1()

from OOPS1 import Vehicle
class Car(Vehicle):
    def show2(self):
        print("Car is a road vehicle")

c = Car()
c.display2()
c.show2()

from OOPS1 import Employee
class Manager(Employee):
    def show3(self):
        print("Employee works under Manager")

d = Manager()
d.display3()
d.show3()

from OOPS1 import Person
class Student(Person):
    def show4(self):
        print("A student is also a person")

e = Student()
e.display4()
e.show4()

from OOPS1 import Bank
class SavingsAccount(Bank):
    def show5(self):
        print("A SavingsAccount")

f = SavingsAccount()
f.display5()
f.show5()

from OOPS1 import Shape
class Rectangle(Shape):
    def show6(self):
        print("Rectangle")

g = Rectangle()
g.display6()
g.show6()

from OOPS1 import Device
class Mobile(Device):
    def show7(self):
        print("Mobile")

h = Mobile()
h.display7()
h.show7()

from OOPS1 import Product
class ElectronicProduct(Product):
    def show8(self):
        print("Electronic Product")

i = ElectronicProduct()
i.display8()
i.show8()

from OOPS1 import Grandparent
class Parent(Grandparent):
    def show9(self):
        print("Parent")