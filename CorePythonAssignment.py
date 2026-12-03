# # CORE PYTHON ASSIGNMENT:

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 1. Create variables for name (string), age (integer), height (float) and is_student (boolean). Print all four values and their types using type()

# a = "John Doe"  # string
# b = 25          # integer
# c = 5.9         # float
# d = True        # boolean

# print("Name:", a, "Type:", type(a))
# print("Age:", b, "Type:", type(b))
# print("Height:", c, "Type:", type(c))
# print("Is Student:", d, "Type:", type(d))

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 2.  Find which of these variable names are valid and which are invalid. Write the reason for every invalid one as a comment: 
# #       a) student_name   b) 2marks   c) _total   d) my-age  e) class   f) Total1   g) first name   h) $price

# # a) student_name - valid
# # b) 2marks - invalid (cannot start with a number)
# # c) _total - valid
# # d) my-age - invalid (cannot contain hyphen)
# # e) class - invalid (reserved keyword)
# # f) Total1 - valid
# # g) first name - invalid (cannot contain space)
# # h) $price - invalid (cannot start with a special character)

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 3. Fix all the wrong variable names in this code and run it: 
# #       1num = 10 
# #       my-name = "Ravi" 
# #       total marks = 90 
# #       for = 5

# num1 = 10
# my_name = "Ravi"
# total_marks = 90
# _for = 5

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 4. Show that Python is case sensitive: create age = 20 and Age = 30, then print both.

# age = 20
# Age = 30
# print("age:", age)
# print("Age:", Age)

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 5. Create a variable x = 10, then change it to x = "Hello", then to x = 3.5. Print the value and type(x) after every change.

# x = 10
# print("Value of x:", x, "Type:", type(x))
# x = "Hello"
# print("Value of x:", x, "Type:", type(x))
# x = 3.5
# print("Value of x:", x, "Type:", type(x))

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 6. Create a variable, print it, delete it using del, and then print it again. Handle the error using try-except (NameError).

# x = 10
# print("Value of x:", x)
# del x
# try:
#     print("Value of x:", x)
# except NameError:
#     print("Variable x is not defined")

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 7. Take name and age from the user and print a sentence like: Ravi is 20 years old.

# name = input("Enter your name: ")
# age = input("Enter your age: ")
# print(name, "is", age, "years old.")

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 8. Create a constant-style variable PI = 3.14. Take the radius from the user and print the area of the circle.

# PI = 3.14
# radius = float(input("Enter the radius of the circle: "))
# area = PI * radius ** 2
# print("The area of the circle is:", area)

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 9. Assign the same value to three variables in one line (a = b = c = 10). Print all three.

# a = b = c = 10
# print("a:", a)
# print("b:", b)
# print("c:", c)

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 10. Assign different values to three variables in one line (x, y, z = 1, 2, 3). Print all three.

# x, y, z = 1, 2, 3
# print("x:", x)
# print("y:", y)
# print("z:", z)

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 11. Assign values of different types in one line: name, age, salary = "Ravi", 20, 25000.5. Print every variable with its type.

# name, age, salary = "Ravi", 20, 25000.5
# print("Name:", name, "Type:", type(name))
# print("Age:", age, "Type:", type(age))
# print("Salary:", salary, "Type:", type(salary))

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 12. Swap two variables a = 5 and b = 10 using a third variable. Print before and after.

# a = 5
# b = 10
# print("Before swapping:")
# print("a:", a)
# print("b:", b)
# c = a
# a = b
# b = c
# print("After swapping:")
# print("a:", a)
# print("b:", b)

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 13. Swap two variables a = 5 and b = 10 using Python's one-line multiple assignment. Print before and after.

# a = 5
# b = 10
# print("Before swapping:")
# print("a:", a)
# print("b:", b)
# a, b = b, a
# print("After swapping:")
# print("a:", a)
# print("b:", b)

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 14. Take a list [10, 20, 30] and unpack it into three variables a, b, c in one line. Print them.

# list_values = [10, 20, 30]
# a, b, c = list_values
# print("a:", a)
# print("b:", b)
# print("c:", c)

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 15. Unpack first, *rest = [1, 2, 3, 4, 5] and print first and rest. Then try a, b = [1, 2, 3] and handle the ValueError using try-except.

# values = [1, 2, 3, 4, 5]
# first, *rest = values
# print("First:", first)
# print("Rest:", rest)

# try:
#     a, b = [1, 2, 3]
# except ValueError as e:
#     print("Error:", e)

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 16. Print all the keywords of Python and the total count using the keyword module.

# from ast import keyword

# print("Keywords:", keyword.kwlist)
# print("Total count:", len(keyword.kwlist))

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 17. Take a word from the user and check whether it is a keyword using keyword.iskeyword(). 
# #     Print "Keyword, cannot be used as a variable name" or "Valid variable name". Test with if, while and name.

# word = input("Enter a word: ")
# if keyword.iskeyword(word):
#     print("Keyword, cannot be used as a variable name")
# else:
#     print("Valid variable name")

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 18. Try to use a keyword as a variable name (for example class = 10). Write the error you get as a comment. Then rename the variable so the program works.

# # class = 10  # SyntaxError: invalid syntax
# class_var = 10  # Renamed variable to avoid using the keyword 'class'
# print("class_var:", class_var)

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 19. Check each word of this list using a loop and print whether it is a keyword. Write as a comment which ones are surprising (hint: print, True, true): 
# #       words = ["if", "print", "True", "true", "None", "def", "Class"]

# words = ["if", "print", "True", "true", "None", "def", "Class"]
# for word in words:
#     if keyword.iskeyword(word):
#         print(f"{word} is a keyword")
#     else:
#         print(f"{word} is not a keyword")

# # Surprising ones:
# # print - not a keyword (it's a built-in function)
# # True - is a keyword
# # true - is not a keyword (it's a variable name)

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 20. Take a letter from the user and print all the Python keywords that start with that letter.

# letter = input("Enter a letter: ").lower()
# matching_keywords = ""
# for word in keyword.kwlist:
#     if word.startswith(letter):
#         matching_keywords += word + " "
# print(f"Keywords starting with '{letter}': {matching_keywords}")

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 21. Take two numbers from the user and print the result of all arithmetic operators: +, -, *, /, //, %, **.

# num1 = float(input("Enter the first number: "))
# num2 = float(input("Enter the second number: "))
# print(f"Addition: {num1 + num2}")
# print(f"Subtraction: {num1 - num2}")
# print(f"Multiplication: {num1 * num2}")
# print(f"Division: {num1 / num2}")
# print(f"Floor Division: {num1 // num2}")
# print(f"Modulus: {num1 % num2}")
# print(f"Exponentiation: {num1 ** num2}")

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 22. Take two numbers from the user and print the result of all comparison operators: ==, !=, >, <, >=, <=.

# num1 = float(input("Enter the first number: "))
# num2 = float(input("Enter the second number: "))
# print(f"Equal: {num1 == num2}")
# print(f"Not Equal: {num1 != num2}")
# print(f"Greater Than: {num1 > num2}")
# print(f"Less Than: {num1 < num2}")
# print(f"Greater Than or Equal: {num1 >= num2}")
# print(f"Less Than or Equal: {num1 <= num2}")

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 23. Take an age from the user. Using logical operators (and, or, not), check whether the age is between 18 and 60 and print True or False.

# age = int(input("Enter your age: "))
# is_between_18_and_60 = age >= 18 and age <= 60
# print(f"Is between 18 and 60: {is_between_18_and_60}")

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 24. Start with x = 10. Use the assignment operators +=, -=, *=, /=, //=, %=, **= one after another and print x after each step.

# x = 10
# x += 5
# print(f"After += 5: {x}")
# x -= 3
# print(f"After -= 3: {x}")
# x *= 2
# print(f"After *= 2: {x}")
# x /= 4
# print(f"After /= 4: {x}")
# x //= 2
# print(f"After //= 2: {x}")
# x %= 3
# print(f"After %= 3: {x}")
# x **= 2
# print(f"After **= 2: {x}")

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 25. Create a list [10, 20, 30, 40]. Take a number from the user and check whether it is present using the membership operators in and not in.

# my_list = [10, 20, 30, 40]
# num = float(input("Enter a number: "))
# if num in my_list:
#     print(f"{num} is present in the list.")
# else:
#     print(f"{num} is not present in the list.")

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 26. Create a = [1, 2, 3], b = [1, 2, 3] and c = a. Compare them using the identity operators is and is not, and also with ==. 
# #     Write why a is b is False as a comment

# a = [1, 2, 3]
# b = [1, 2, 3]
# c = a

# print(f"a is b: {a is b}")  # False, because they are different objects in memory
# print(f"a is c: {a is c}")  # True, because they refer to the same object
# print(f"a == b: {a == b}")  # True, because they have the same elements

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 27. Take two numbers and print the result of the bitwise operators &, |, ^, <<, >>.

# num1 = int(input("Enter the first number: "))
# num2 = int(input("Enter the second number: "))
# print(f"Bitwise AND: {num1 & num2}")
# print(f"Bitwise OR: {num1 | num2}")
# print(f"Bitwise XOR: {num1 ^ num2}")
# print(f"Left Shift: {num1 << num2}")
# print(f"Right Shift: {num1 >> num2}")

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 28. Take a number from the user and find whether it is even or odd using the % operator.

# number = int(input("Enter a number: "))
# if number % 2 == 0:
#     print(f"{number} is even.")
# else:
#     print(f"{number} is odd.")

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 29. Take principal, rate and time from the user and calculate the simple interest using arithmetic operators.

# principal = float(input("Enter the principal amount: "))
# rate = float(input("Enter the rate of interest (in %): "))
# time = float(input("Enter the time (in years): "))

# simple_interest = (principal * rate * time) / 100
# print(f"The simple interest is: {simple_interest}")

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 30.  Find the output of the following expression by hand first, then run it. Then add brackets to change the answer. Write a comment on operator precedence:
# #        result = 10 + 5 * 2 ** 2 // 3

# result = 10 + 5 * 2 ** 2 // 3
# print(f"Result without brackets: {result}")  # Output: 13
# # Operator precedence: Exponentiation (**) has the highest precedence, followed by multiplication (*) and division (//), and finally addition (+).

# # Adding brackets to change the answer:
# result_with_brackets = (10 + 5) * (2 ** 2) // 3
# print(f"Result with brackets: {result_with_brackets}")  # Output: 20

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 31. Take three numbers from the user and find the largest of them using comparison and logical (and) operators.

# num1 = float(input("Enter the first number: "))
# num2 = float(input("Enter the second number: "))
# num3 = float(input("Enter the third number: "))

# if num1 >= num2 and num1 >= num3:
#     print(f"The largest number is: {num1}")
# elif num2 >= num1 and num2 >= num3:
#     print(f"The largest number is: {num2}")
# else:
#     print(f"The largest number is: {num3}")

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 32. Take two numbers using input() and print their sum. First without type casting (observe the output), then with int(). 
# #     Write what you observe as a comment.

# a = input("Enter the first number: ")
# b = input("Enter the second number: ")
# print(f"Sum without type casting: {a + b}")  # Output: concatenation of strings

# a = int(input("Enter the first number: "))
# b = int(input("Enter the second number: "))
# print(f"Sum with type casting: {a + b}")  # Output: sum of integers

# #--------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 33. Convert the following and print the type of each result: a) int("100")   b) float("3.5")   c) str(50) d) int(9.99)    e) float(10)

# print(f"a) int('100'): {int('100')} (Type: {type(int('100'))})")
# print(f"b) float('3.5'): {float('3.5')} (Type: {type(float('3.5'))})")
# print(f"c) str(50): {str(50)} (Type: {type(str(50))})")
# print(f"d) int(9.99): {int(9.99)} (Type: {type(int(9.99))})")
# print(f"e) float(10): {float(10)} (Type: {type(float(10))})")

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 34. Convert these values to bool and print the results. Write which values give False as a comment: 
# #       0, 1, "", "Hello", [], [1, 2], 0.0, None

# values = [0, 1, "", "Hello", [], [1, 2], 0.0, None]
# for value in values:
#     print(f"Value: {value}, Bool: {bool(value)}")   

# # Values that give False: 0, "", [], 0.0, None

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 35. Convert the string "Python" into a list, a tuple and a set using list(), tuple() and set(). Print the results.

# string_value = "Python"
# list_value = list(string_value)
# tuple_value = tuple(string_value)
# set_value = set(string_value)

# print(f"String: {string_value}")
# print(f"List: {list_value}")
# print(f"Tuple: {tuple_value}")
# print(f"Set: {set_value}")

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 36. Convert the list ["1", "2", "3"] into a list of integers using a loop. Then convert the list [1, 2, 3] into a tuple and a set.

# string_list = ["1", "2", "3"]
# int_list = []
# for item in string_list:
#     int_list.append(int(item))

# print(f"String list: {string_list}")
# print(f"Integer list: {int_list}")

# tuple_value = tuple(int_list)
# set_value = set(int_list)

# print(f"Tuple: {tuple_value}")
# print(f"Set: {set_value}")

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 37. Run int("3.5") and observe the error. Write the error as a comment and fix it using int(float("3.5")).

# int("3.5")  # ValueError: invalid literal for int() with base 10: '3.5'
# fixed_value = int(float("3.5"))
# print(f"Fixed value: {fixed_value}")

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 38. Convert the number 25 into binary, octal and hexadecimal using bin(), oct() and hex(). 
# #     Also convert the string "1010" from binary to decimal using int("1010", 2).

# number = 25
# binary_value = bin(number)
# octal_value = oct(number)
# hexadecimal_value = hex(number)
# decimal_value = int("1010", 2)

# print(f"Number: {number}")
# print(f"Binary: {binary_value}")
# print(f"Octal: {octal_value}")
# print(f"Hexadecimal: {hexadecimal_value}")
# print(f"Decimal (from binary '1010'): {decimal_value}")

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 39. Convert the number 65 into a character using chr() and the character "A" into its number using ord().

# number = 65
# character = chr(number)
# print(f"Number: {number}")
# print(f"Character: {character}")

# character = "A"
# number = ord(character)
# print(f"Character: {character}")
# print(f"Number: {number}")

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 40. Take name, age and salary from the user using correct type casting (str, int, float). Add a 10% bonus to the salary and print a proper sentence. 
# #     Handle wrong input using try-except (ValueError).


# try:
#     name = str(input("Enter your name: "))
#     age = int(input("Enter your age: "))
#     salary = float(input("Enter your salary: "))

#     bonus = salary * 0.10
#     total_salary = salary + bonus

#     print(f"Hello {name}, you are {age} years old.")
#     print(f"Your salary after a 10% bonus is {total_salary:.2f}")

# except ValueError:
#     print("Invalid input! Please enter age as an integer and salary as a number.")

# #-------------------------------------------------------------------------------------------------------------------------------------------------------------