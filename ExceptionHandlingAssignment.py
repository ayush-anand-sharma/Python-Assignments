# # EXCEPTIONS HANDLING ASSIGNMENT :

# #------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 1: Demonstrating a Syntax Error

# # Incorrect program (Syntax Error)
# # Missing closing bracket
# # print("Hello World")
# # Corrected program
# print("Hello World")
# # Output:
# # Hello World

# #------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 2: Demonstrating a Runtime Error
# # Printing a message before the error
# print("Program started")
# # This line causes a ZeroDivisionError
# result = 10 / 0
# # This line will not execute because of the error
# print("Program completed")

# #------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 3: Demonstrating a Logical Error

# # Incorrect program (Logical Error)
# num1 = 10
# num2 = 20
# # Wrong formula for calculating average
# average = num1 + num2 / 2
# print("Incorrect Average:", average)
# # Corrected program
# # Add both numbers first, then divide by 2
# average = (num1 + num2) / 2
# print("Correct Average:", average)
# # Output:
# # Incorrect Average: 20.0
# # Correct Average: 15.0

# #------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 4: Successful and Unsuccessful Program Termination

# # Program 1: Successful Termination
# print("Program started")
# # Performing a simple calculation
# a = 10
# b = 5
# print("Sum:", a + b)
# # This statement will execute
# print("Program ended successfully")
# # Program 2: Unsuccessful Termination
# print("\nProgram started")
# # This line causes a ZeroDivisionError
# result = 10 / 0
# # This statement will not execute
# print("Program ended unsuccessfully")

# #------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 5: Handling ZeroDivisionError using try-except

# # Taking two numbers from the user
# num1 = float(input("Enter first number: "))
# num2 = float(input("Enter second number: "))
# try:
#     # Dividing the two numbers
#     result = num1 / num2
#     print("Result:", result)
# except ZeroDivisionError:
#     # Handling division by zero
#     print("Error: Cannot divide by zero")

# #------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 6: Handling ValueError using try-except

# try:
#     # Taking an integer input from the user
#     num = int(input("Enter an integer: "))
#     # Calculating the square of the number
#     square = num * num
#     # Printing the result
#     print("Square of the number:", square)
# except ValueError:
#     # Handling invalid input (text instead of integer)
#     print("Error: Please enter a valid integer")

# #------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 7: Handling IndexError using try-except

# # Creating a list
# numbers = [10, 20, 30]
# try:
#     # Taking index input from the user
#     index = int(input("Enter an index (0-2): "))
#     # Printing the element at the given index
#     print("Element:", numbers[index])
# except IndexError:
#     # Handling an invalid list index
#     print("Error: Index is out of range")
# except ValueError:
#     # Handling non-integer input
#     print("Error: Please enter a valid integer")

# #------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 8: Handling KeyError using try-except

# # Creating a dictionary
# student = {"name": "Ravi", "age": 20}
# try:
#     # Taking a key from the user
#     key = input("Enter a key (name/age): ")
#     # Printing the value of the entered key
#     print("Value:", student[key])
# except KeyError:
#     # Handling a key that does not exist
#     print("Error: Key not found in dictionary")

# #------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 9: Handling FileNotFoundError using try-except

# try:
#     # Taking file name from the user
#     filename = input("Enter file name: ")
#     # Opening the file in read mode
#     file = open(filename, "r")
#     # Reading and printing file content
#     content = file.read()
#     print("File Content:")
#     print(content)
#     # Closing the file
#     file.close()
# except FileNotFoundError:
#     # Handling the case when the file does not exist
#     print("Error: File not found")

# #------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 10: Handling Multiple Exceptions using try-except

# try:
#     # Taking two numbers from the user
#     num1 = float(input("Enter first number: "))
#     num2 = float(input("Enter second number: "))
#     # Dividing the two numbers
#     result = num1 / num2
#     # Printing the result
#     print("Division Result:", result)
# except ZeroDivisionError:
#     # Handling division by zero
#     print("Error: Cannot divide by zero")
# except ValueError:
#     # Handling invalid input
#     print("Error: Please enter valid numbers")

# #------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 11: Handling Exception using Exception as e

# try:
#     # Taking input from the user and converting it to integer
#     num = int(input("Enter a number: "))
#     # Printing the entered number
#     print("Number:", num)
# except Exception as e:
#     # Handling any error and printing its message
#     print("Error occurred:", e)

# #------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 12: Demonstrating Three Predefined Exceptions

# # 1. Handling TypeError
# try:
#     # Adding a string and an integer causes TypeError
#     result = "Hello" + 10
# except TypeError:
#     print("TypeError: Cannot add string and integer")

# # 2. Handling IndexError
# try:
#     # Creating a list
#     numbers = [10, 20, 30]
#     # Accessing an invalid index
#     print(numbers[5])
# except IndexError:
#     print("IndexError: List index is out of range")

# # 3. Handling NameError
# try:
#     # Using an undefined variable
#     print(value)
# except NameError:
#     print("NameError: Variable is not defined")

# #------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 13: Using try-except-finally

# try:
#     # Taking two numbers from the user
#     num1 = float(input("Enter first number: "))
#     num2 = float(input("Enter second number: "))
#     # Dividing the two numbers
#     result = num1 / num2
#     # Printing the result
#     print("Division Result:", result)
# except ZeroDivisionError:
#     # Handling division by zero
#     print("Error: Cannot divide by zero")
# except ValueError:
#     # Handling invalid input
#     print("Error: Please enter valid numbers")
# finally:
#     # This block always executes
#     print("Program finished")

# #------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 14: Correct Order of Except Blocks

# try:
#     # This line causes ZeroDivisionError
#     print(10 / 0)
# except ZeroDivisionError:
#     # Handling division by zero
#     print("Divide by zero")
# except Exception:
#     # Handling all other general errors
#     print("General error")

# #------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 15: Nested try-except-finally

# try:
#     # Outer try block
#     try:
#         # Inner try takes integer input
#         num = int(input("Enter an integer: "))
#     except ValueError:
#         # Handling invalid integer input
#         print("Error: Please enter a valid integer")
#         num = 1
#     finally:
#         # Inner finally block always executes
#         print("Inner finally block executed")
#     # Dividing 100 by the entered number
#     result = 100 / num
#     print("Result:", result)
# except ZeroDivisionError:
#     # Handling division by zero
#     print("Error: Cannot divide by zero")
# finally:
#     # Outer finally block always executes
#     print("Outer finally block executed")

# #------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 16: Nested try-except with different exceptions

# try:
#     # Outer try block
#     print("Outer try block started")
#     try:
#         # Inner try block
#         print("Inner try block started")
#         # This line causes ZeroDivisionError
#         result = 10 / 0
#     except ValueError:
#         # This block will not handle ZeroDivisionError
#         print("Inner except: ValueError occurred")
#     print("Inner try block completed")
# except ZeroDivisionError:
#     # Outer except handles the ZeroDivisionError
#     print("Outer except: ZeroDivisionError handled")

# #------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 17: Demonstrating os._exit(0) with finally

# # Importing os module
# import os

# try:
#     # Printing Hello
#     print("Hello", flush=True)
#     # Immediately terminating the program
#     os._exit(0)
# finally:
#     # This block will not execute
#     print("Finally")
# # Answer:
# # No, "Finally" is not printed because os._exit(0)
# # terminates the program immediately without executing
# # the finally block.

# #------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 18: Creating a User-Defined Exception

# # Defining a custom exception
# class InvalidAgeError(Exception):
#     pass

# try:
#     # Taking age input from the user
#     age = int(input("Enter your age: "))
#     # Checking whether age is below 18
#     if age < 18:
#         raise InvalidAgeError("Age must be 18 or above")
#     # Printing message if age is valid
#     print("You are eligible")
# except InvalidAgeError as e:
#     # Handling the custom exception
#     print("InvalidAgeError:", e)
# except ValueError:
#     # Handling invalid input
#     print("Error: Please enter a valid age")

# #------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 19: Creating a Customized Exception

# # Defining a custom exception class
# class WeakPasswordError(Exception):
#     # Initializing the exception with a message
#     def __init__(self, message):
#         self.message = message
#         super().__init__(message)

# try:
#     # Taking password input from the user
#     password = input("Enter your password: ")
#     # Checking password length
#     if len(password) < 8:
#         raise WeakPasswordError("Password must contain at least 8 characters")
#     # Printing message if password is valid
#     print("Password is strong")
# except WeakPasswordError as e:
#     # Printing the custom exception message
#     print("WeakPasswordError:", e)

# #------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 20: Mini ATM Program using Custom Exceptions

# # Defining custom exception for invalid PIN
# class InvalidPinError(Exception):
#     pass

# # Defining custom exception for insufficient balance
# class InsufficientBalanceError(Exception):
#     pass

# # Initial account balance
# balance = 5000
# try:
#     # Taking PIN from the user
#     pin = int(input("Enter your ATM PIN: "))
#     # Checking whether PIN is correct
#     if pin != 1234:
#         raise InvalidPinError("Invalid PIN")
#     # Taking withdrawal amount
#     amount = float(input("Enter withdrawal amount: "))
#     # Checking account balance
#     if amount > balance:
#         raise InsufficientBalanceError("Insufficient balance")
#     # Deducting withdrawal amount
#     balance = balance - amount
#     # Displaying successful transaction
#     print("Withdrawal successful")
#     print("Remaining balance:", balance)
# except InvalidPinError as e:
#     # Handling invalid PIN
#     print("InvalidPinError:", e)
# except InsufficientBalanceError as e:
#     # Handling insufficient balance
#     print("InsufficientBalanceError:", e)
# except ValueError:
#     # Handling invalid input
#     print("Error: Please enter valid input")
# finally:
#     # This block always executes
#     print("Thank you for using ATM")

# #------------------------------------------------------------------------------------------------------------------------------------------------------------