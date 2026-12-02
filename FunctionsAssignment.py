# # Functions Assignment :-

# #-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #1. Write a function greet() that prints Hello, Welcome to Python! Call it 3 times.

# def greet():
#     print("Hello, Welcome to Python!")
# greet()
# greet()
# greet()

# #-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #2. Write a function add(a, b) that prints the sum of two numbers. Call it with the values 10 and 20.

# def add(a, b):
#     print(a + b)
# add(10, 20)

# #-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #3. Write a function multiply(a, b) that returns the product of two numbers. Store the result in a variable and print it.

# def multiply(a,b):
#     c= a*b
#     print(c)
# multiply(10,10)

# #-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #4. Write a function square(n) that returns the square of a number. Print square(5) and square(12).

# def square(n):
#     return n*n
# print(square(5))
# print(square(12))

# #-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #5. Write a function is_even(n) that returns True if the number is even, otherwise False.

# def is_even(n):
#     if n % 2 == 0:
#         return True
#     else:
#         return False
# print(is_even(4))
# print(is_even(5))

# #-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #6. Write a function max_of_three(a, b, c) that returns the largest of three numbers without using the built-in max().

# def max_of_three(a, b, c):
#     if a >= b and a >= c:
#         return a
#     elif b >= a and b >= c:
#         return b
#     else:
#         return c
# print(max_of_three(10, 20, 30))
# print(max_of_three(50, 20, 30))
# print(max_of_three(10, 60, 30))

# #-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #7. Write a program with a global variable name = "Ravi". Create a function that prints this global variable and call it.

# name = "Ravi"
# def print_name():
#     print(name)
# print_name()

# #-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #8. Create a function with a local variable city = "Jaipur" and print it inside the function. Then try printing it outside and write in a comment why it fails.

# def print_city():
#     city = "Jaipur"
#     print(city)
# print_city()
# # print(city)  # This will cause a NameError because city is a local variable and is not accessible outside the function.

# #-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #9. What will be the output of this code? Why does the error occur? 
# # def show():    
# #       x = 50    
# #       print(x) 
# # show() 
# # print(x)

# # The error occurs because x is a local variable defined inside the function show() and is not accessible outside of it.
# #  When we try to print(x) outside the function, it raises a NameError since x is not defined in that scope.

# #-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #10. Predict the output (local variable priority): 
# # x = 100 
# # def test():
# #     x = 10
# #     print("Inside:", x) 
# # test() 
# # print("Outside:", x)

# # The priority of local variables means that the local variable x inside the function test() will be used when we print it inside the function.
# # Therefore, the output will be:
# # Inside: 10
# # Outside: 100

# #-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #11. Using the same variable name value = 5 as both global and local, write a program that proves the local variable gets priority inside the function.

# value = 5
# def test():
#     value = 10
#     print("Inside:", value)
# test()
# print("Outside:", value)

# #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #12. Using globals(), write a function that has a local variable a = 20 and a global variable a = 99. Print both values from inside the function.

# a = 99
# def test():
#     a = 20
#     print("Local a:", a)
#     print("Global a:", globals()['a'])
# test()

# #-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #13. Write a function increase() that uses the global keyword to add 10 to a global variable count = 0. Call it 3 times and print count.

# count = 0
# def increase():
#     global count
#     count = count + 10
#     print("Count after increase:", count)
# increase()
# increase()
# increase()

# #-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #14. Create a global variable balance = 1000. Write two functions, deposit(amount) and withdraw(amount), that modify the global balance. Show the balance after a few operations.

# balance = 1000
# def deposit(amount):
#     global balance
#     balance = balance + amount
#     print("Balance after deposit:", balance)

# def withdraw(amount):
#     global balance
#     balance = balance - amount
#     print("Balance after withdraw:", balance)

# # Example usage:
# print("Initial balance:", balance)
# deposit(500)
# withdraw(200)
# deposit(1000)

# #-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #15. (Positional arguments) Write a function student_info(name, age, course) that prints the details. Call it with positional arguments. 
# #     Then change the order of the arguments and observe what happens.

# def student_info(name, age, course):
#     print(f"Name: {name}, Age: {age}, Course: {course}")

# # Call the function with positional arguments
# student_info("Alice", 20, "Computer Science")

# # Change the order of the arguments and observe what happens
# student_info("Bob", "Computer Science", 22)

# #-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #16. (Keyword arguments) Call the same student_info() function using keyword arguments in a different order. Does the output stay correct?

# def student_info(course="Mathematics", name="Charlie", age=21):
#     print(f"Name: {name}, Age: {age}, Course: {course}")

# # Call the function using keyword arguments in a different order
# student_info(age=22, name="David", course="Physics")

# # Change the order of keyword arguments
# student_info(course="Chemistry", age=23, name="Eve")

# #-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #17. (Default arguments) Write a function power(base, exp=2) that returns base ** exp. Call it with one argument, and then with two arguments.

# def power(base, exp=2):
#     return base ** exp

# # Call the function with one argument
# print(power(5))

# # Call the function with two arguments
# print(power(5, 3)) # It will return 125 because 5 raised to the power of 3 is 125.

# #-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #18. Write a function introduce(name, country="India") that prints My name is <name> and I am from <country>. 
# #    Call it in 3 ways: only name, name and country by position, and name and country by keyword.

# def introduce(name, country="India"):
#     print(f"My name is {name} and I am from {country}.")

# # Call it in 3 ways: only name, name and country by position, and name and country by keyword.
# introduce("Alice")
# introduce("Bob", "USA")
# introduce(name="Charlie", country="UK")

# #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #19. (Variable-length *args) Write a function total(*numbers) that returns the sum of any number of arguments. Test it with 2 numbers, 5 numbers, and no numbers.

# def total(*numbers):
#     return sum(numbers)

# # Test the function with different numbers of arguments
# print(total(1, 2))  # Output: 3
# print(total(1, 2, 3, 4, 5))  # Output: 15
# print(total())  # Output: 0

# #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #20. Write a function average(*nums) that returns the average of all given numbers. If no number is given, return 0.

# def average(*nums):
#     if len(nums) == 0:
#         return 0
#     return sum(nums) / len(nums)

# # Test the function with different numbers of arguments
# print(average(10, 20, 30))  # Output: 20.0
# print(average(5, 15))  # Output: 10.0
# print(average())  # Output: 0

# #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #21. (Keyword variable-length **kwargs) Write a function show_details(**info) that prints each key and value. Call it with name="Amit", age=20, city="Delhi".

# def show_details(**info):
#     for key, value in info.items():
#         print(f"{key}: {value}")

# # Call the function with keyword arguments
# show_details(name="Amit", age=20, city="Delhi")

# #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #22. Write a function profile(name, *hobbies, **details) that prints the name, then the hobbies, then the details. 
# #    Call it with a name, 3 hobbies, and 2 extra details such as age and city.

# def profile(name, *hobbies, **details):
#     print(f"Name: {name}")
#     print("Hobbies:")
#     for hobby in hobbies:
#         print(f"- {hobby}")
#     print("Details:")
#     for key, value in details.items():
#         print(f"{key}: {value}")

# # Call the function with a name, 3 hobbies, and 2 extra details
# profile("Alice", "Reading", "Swimming", "Cooking", age=25, city="New York")

# #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #23. Find the errors in the code below and fix them: 

# # def demo(a, b=10, c): #position of default parameter is incorrect, default parameter should come after non-default parameters.
# #     print(a, b, c) 
# # def info(name, age):
# #     print(name, age) 
# # info(age=20, "Riya") # Position of arguments is incorrect, keyword argument should come after positional arguments.
# # info("Riya", 20, 30) # Only 2 arguments are expected, but 3 were given.

# # The errors in the code are related to the order of parameters and the way arguments are passed.
# # In the function demo, the default parameter b should come after the non-default parameter c.

# # Corrected code:
# def demo(a, c, b=10):
#     print(a, b, c)
# def info(name, age):
#     print(name, age)
# # Call the info function with correct argument order
# info("Riya", age=20)  # Corrected the order of arguments
# info("Riya", 20)  # This call is valid as it matches the function signature
# demo(1, 2)  # Example call to demo function

# #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #24. Write a function calculator(a, b, operation="add") that returns the result of add, subtract, multiply, or divide depending on operation. 
# #    Handle division by zero by returning a message.

# def calculator(a, b, operation="add"):
#     if operation == "add":
#         return a + b
#     elif operation == "subtract":
#         return a - b
#     elif operation == "multiply":
#         return a * b
#     elif operation == "divide":
#         if b == 0:
#             return "Error: Division by zero"
#         return a / b
#     else:
#         return "Invalid operation"

# print(calculator(float(input("Enter first number: ")), 
#                  float(input("Enter second number: ")), 
#                  input("Enter operation (add, subtract, multiply, divide): "))
#                  )

# #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #25. Write a function count_calls() that uses a global variable to count how many times it has been called, and prints the count each time.

# count = 0
# def count_calls():
#     global count
#     count = count + 1
#     print(f"Function has been called {count} times.")
# count_calls()
# count_calls()
# count_calls()

# #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# #26. Look at these two functions and say what each one outputs. Explain the difference between print and return. 
# def f1(x):
#     print(x * 2) # Prints the value of x multiplied by 2 to the console, but does not return any value to the caller.
# def f2(x):
#     return x * 2 # Returns the value of x multiplied by 2 to the caller, but does not print anything to the console.
# a = f1(5) # It will print 10 to the console because f1 prints the value of x multiplied by 2, but it does not return any value, so a will be assigned None.
# b = f2(5) # It will return 10 to the caller because f2 returns the value of x multiplied by 2, but it does not print anything to the console, so b will be assigned 10.
# print(a) # It will print None because f1 does not return any value, it only prints to the console.
# print(b) # It will print 10 because f2 returns the value of x multiplied by 2, which is assigned to b and then printed.

# #------------------------------------------------------------------------------------------------------------------------------------------------------------------------------