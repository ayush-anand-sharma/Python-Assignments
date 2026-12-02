# # Object Oriented Programming Assignments

# #-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# # Question :- 
# # Can we create a strongly private super class or parent class in python??

# # """ Below is how i tried to create a strongly private super class or parent class in python 
# # but it is not working as expected.:"""
# # class __bike(): 

# #     """ Below is a strongly private inner class with bike name and it's working fine.
# #     But i want to make the outer class strongly private so that no one can call it outside the class"""
# #     class __bike():
# #         def __init__(self, name):
# #             self.name = name
# #             print("This is a strongly private class with bike name:", self.name)

# #     def __init__(self, name):
# #         self.name = name

# #     def sound(self):
# #         print("Bike sound is brum brum", self.name)

# # """ Below is how i called the ""___bike" class and it is working fine 
# # but i want to make it strongly private so that no one can call it outside the class. """
# # b = __bike("Honda")
# # b.sound()
# # b.__bike()

# # In Python, there is no concept of "strongly private" classes or methods like in some other programming languages.
# # The double underscore prefix (__) is used for name mangling, which makes it harder to access the class or method from outside, but it does not make it truly private.
# # The outer class __bike can still be accessed and instantiated from outside the class, as shown in your example. The inner class __bike is also accessible, 
# # but it is name-mangled to _bike__bike, which makes it less straightforward to access.
# # If you want to indicate that a class or method is intended for internal use only, you can use a single underscore prefix (_) to signal that it is a "protected" member, 
# # but this is only a convention and does not enforce any access restrictions.

# #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #1. Create a class Student with a constructor that takes name and age and stores them as instance variables.
# #   Create an object with name "Ravi" and age 20, then print the name and the age (on separate lines)

# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

# student = Student("Ravi", 20)
# print(student.name)
# print(student.age)

# #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #2. Create a class Car with a constructor that takes brand and color. Add a method show() that prints the details. Create the object Car("Toyota", "Red") and call show().

# class Car:
#     def __init__(self, brand, color):
#         self.brand = brand
#         self.color = color

#     def show(self):
#         print(f"Car Brand: {self.brand}, Color: {self.color}")

# car = Car("Toyota", "Red")
# car.show()

# #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #3. Create a class Person whose constructor takes name with the default value "Guest". 
# #   Create one object without giving a name and another object with the name "Amit". Print the name of both objects.

# class Person:
#     def __init__(self, name="Guest"):
#         self.name = name

# person1 = Person()
# person2 = Person("Amit")

# print(person1.name)
# print(person2.name)

# #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #4. Create a class Rectangle with a constructor taking length and breadth, and a method area() that returns the area. 
# #   Create a rectangle with length 5 and breadth 3 and print its area.

# class Rectangle:
#     def __init__(self, length, breadth):
#         self.length = length
#         self.breadth = breadth

#     def area(self):
#         return self.length * self.breadth


# rect = Rectangle(5, 3)
# print(rect.area())

# #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #5. Create a class Book whose constructor prints "Book object created". Create two objects of this class.

# class Book:
#     def __init__(self):
#         print("Book object created")

# book1 = Book()
# book2 = Book()

# #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #6. Instance variable: Create a class Dog with an instance variable name set through the constructor. Create two dogs named "Tommy" and "Bruno" and print the name of each.

# class Dog:
#     def __init__(self, name):
#         self.name = name

# dog1 = Dog("Tommy")
# dog2 = Dog("Bruno")

# print(dog1.name)
# print(dog2.name)

# #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #7. Static (class) variable: Create a class Student with a static variable school = "ABC School". 
# #   Create an object, then print the school using the class name and again using the object.

# class Student:
#     school = "ABC School"

#     def __init__(self, name):
#         self.name = name

# student1 = Student("Alice")
# print(Student.school)
# print(student1.school)

# #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #8. Local variable: Create a class Calculator with a method add_numbers() that has two local variables a = 10 and b = 20 and returns their sum. 
# #   Print the result of calling the method.

# class Calculator:
#     def add_numbers(self):
#         a = 10
#         b = 20
#         return a + b

# calc = Calculator()
# print(calc.add_numbers())

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #9. Instance method: Create a class Circle with a constructor taking radius and an instance method area() that returns 3.14 * radius * radius. 
# #   Print the area of a circle with radius 2.

# class Circle:
#     def __init__(self, radius):
#         self.radius = radius

#     def area(self):
#         return 3.14 * self.radius * self.radius

# # #   Print the area of a circle with radius 2.
# circle = Circle(2)
# print(circle.area())

# #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #10. Class method: Create a class Counter with a static variable count = 0 and a class method increase() that adds 1 to count. 
# #    Call increase() two times using the class name and print count.

# class Counter:
#     count = 0

#     @classmethod
#     def increase(cls):
#         cls.count += 1

# Counter.increase()
# Counter.increase()
# print(Counter.count)

# #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #11. Static method: Create a class MathOps with a static method add(a, b) that returns the sum. Call it without creating an object and print add(5, 7).

# class MathOps:
#     @staticmethod
#     def add(a, b):
#         return a + b

# print(MathOps.add(5, 7))

# #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #12. Create a class BankAccount with a private variable __balance (set through the constructor), a method deposit(amount) and a method get_balance(). 
# #    Create an account with 1000, deposit 500 and print the balance.

# class BankAccount:
#     def __init__(self, balance):
#         self.__balance = balance

#     def deposit(self, amount):
#         self.__balance += amount

#     def get_balance(self):
#         return self.__balance

# account = BankAccount(1000)
# account.deposit(500)
# print(account.get_balance())

# #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #13. Create a class Employee with a private variable __salary = 20000 and a method get_salary(). Print the salary using get_salary(). 
# #    Then, inside a try-except block, try to print emp.__salary directly and, if an AttributeError occurs, print "Cannot access private variable".

# class Employee:
#     def __init__(self):
#         self.__salary = 20000

#     def get_salary(self):
#         return self.__salary

# emp = Employee()
# print(emp.get_salary())

# try:
#     print(emp.__salary)
# except AttributeError:
#     print("Cannot access private variable")

# #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #14. Create an abstract class Shape with an abstract method area(). 
# #    Create a class Square that inherits from Shape and implements area() using a side length given in the constructor. Print the area of a square with side 4. 

# from abc import ABC, abstractmethod

# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass

# class Square(Shape):
#     def __init__(self, side):
#         self.side = side

#     def area(self):
#         return self.side * self.side

# square = Square(4)
# print(square.area())

# #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #15. Create an abstract class Vehicle with an abstract method start(). Create two child classes Car (start prints "Car started") and Bike (start prints "Bike started"). 
# #    Create one object of each and call start(). 

# from abc import ABC, abstractmethod

# class Vehicle(ABC):
#     @abstractmethod
#     def start(self):
#         pass

# class Car(Vehicle):
#     def start(self):
#         print("Car started")

# class Bike(Vehicle):
#     def start(self):
#         print("Bike started")

# car = Car()
# bike = Bike()

# car.start()
# bike.start()

# #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #16. Create an abstract class Animal with an abstract method sound(). Inside a try-except block, try to create an object of Animal directly. 
# #    If a TypeError occurs, print "Cannot create object of abstract class".

# from abc import ABC, abstractmethod

# class Animal(ABC):
#     @abstractmethod
#     def sound(self):
#         pass

# try:
#     animal = Animal()
# except TypeError:
#     print("Cannot create object of abstract class")

# #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #17. Method overriding: Create a class Animal with a method speak() that prints "Animal makes a sound". 
# #    Create a class Dog that inherits Animal and overrides speak() to print "Dog barks". Create a Dog object and call speak().

# class Animal:
#     def speak(self):
#         print("Animal makes a sound")

# class Dog(Animal):
#     def speak(self):
#         print("Dog barks")

# dog = Dog()
# dog.speak()

# #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 18. Method overloading: Create a class Calculator with one method add(a, b, c=0) that returns the sum, so it works with both 2 and 3 numbers. Print add(2, 3) and add(2, 3, 4).

# class Calculator:
#     def add(self, a, b, c=0):
#         return a + b + c

# calc = Calculator()
# print(calc.add(2, 3))
# print(calc.add(2, 3, 4))

# #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #19. Polymorphism: Create two classes Cat and Dog, each with a method sound() that prints "Meow" and "Bark" respectively. 
# #    Put one object of each in a list and use a for loop to call sound() on every object.

# class Cat:
#     def sound(self):
#         print("Meow")

# class Dog:
#     def sound(self):
#         print("Bark")

# cat = Cat()
# dog = Dog()

# animals = [cat, dog]

# for animal in animals:
#     animal.sound()

# #-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #20. Single inheritance: Create a class Person with a method greet() that prints "Hello, I am a person". 
# #    Create a class Student that inherits Person and has a method study() that prints "I am studying". Create a Student object and call both methods.

# class Person:
#     def greet(self):
#         print("Hello, I am a person")

# class Student(Person):
#     def study(self):
#         print("I am studying")

# student = Student()
# student.greet()
# student.study()

# #-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #21. Multilevel inheritance: Create Grandfather (method house() prints "Grandfather has a house"), Father inheriting Grandfather (method car() 
# #    prints "Father has a car") and Son inheriting Father (method bike() prints "Son has a bike"). Create a Son object and call all three methods.

# class Grandfather:
#     def house(self):
#         print("Grandfather has a house")

# class Father(Grandfather):
#     def car(self):
#         print("Father has a car")

# class Son(Father):
#     def bike(self):
#         print("Son has a bike")

# son = Son()
# son.house()
# son.car()
# son.bike()

# #-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #22. Multiple inheritance: Create Father (method skill1() prints "Father: Driving") and Mother (method skill2() prints "Mother: Cooking"). 
# #    Create a class Child that inherits both. Create a Child object and call both methods.

# class Father:
#     def skill1(self):
#         print("Father: Driving")

# class Mother:
#     def skill2(self):
#         print("Mother: Cooking")

# class Child(Father, Mother):
#     pass

# child = Child()
# child.skill1()
# child.skill2()

# #-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #23. Hierarchical inheritance: Create a parent class Animal with method eat() that prints "Eating food". 
# #    Create two child classes Dog (method bark() prints "Dog barks") and Cat (method meow() prints "Cat meows"). 
# #    Create one object of each child and call eat() and its own method.

# class Animal:
#     def eat(self):
#         print("Eating food")

# class Dog(Animal):
#     def bark(self):
#         print("Dog barks")

# class Cat(Animal):
#     def meow(self):
#         print("Cat meows")

# dog = Dog()
# cat = Cat()

# dog.eat()
# dog.bark()

# cat.eat()
# cat.meow()

# #-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #24. Hybrid inheritance: Create class A (method show_a() prints "Class A"), B and C both inheriting A (show_b() prints "Class B", show_c() prints "Class C"), 
# #    and class D inheriting both B and C (show_d() prints "Class D"). Create a D object and call all four methods.

# class A:
#     def show_a(self):
#         print("Class A")

# class B(A):
#     def show_b(self):
#         print("Class B")

# class C(A):
#     def show_c(self):
#         print("Class C")

# class D(B, C):
#     def show_d(self):
#         print("Class D")

# d = D()
# d.show_a()
# d.show_b()
# d.show_c()
# d.show_d()

# #-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #25. Constructor in inheritance: Create a parent class Person with a constructor taking name. 
# #    Create a child class Student whose constructor takes name and marks and uses super() to call the parent constructor. 
# #    Create Student("Riya", 85) and print the name and the marks

# class Person:
#     def __init__(self, name):
#         self.name = name

# class Student(Person):
#     def __init__(self, name, marks):
#         super().__init__(name)
#         self.marks = marks

# student = Student("Riya", 85)
# print("Name:", student.name)
# print("Marks:", student.marks)

# #-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------