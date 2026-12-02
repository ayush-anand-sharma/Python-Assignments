# # Funtions Assignment

# #-------------------------------------------------------------------------------------------------------------------------------------------

# #1.  Write a lambda function that returns the square of a number. Use it to print the square of 6.

# square = lambda x: x ** 2
# print(square(6))

# #-------------------------------------------------------------------------------------------------------------------------------------------

# #2.  Write a lambda function that takes two numbers and returns their product. Print the result for 4 and 5

# product = lambda x, y: x * y
# print(product(4, 5))

# #-------------------------------------------------------------------------------------------------------------------------------------------

# #3. Write a lambda function that returns True if a number is even, otherwise False. Test it with 10 and 7 (print both results).

# is_even = lambda x: x % 2 == 0
# print(is_even(10))  # True
# print(is_even(7))   # False

# #-------------------------------------------------------------------------------------------------------------------------------------------

# #4. Using map() and lambda, double every number of the list [1, 2, 3, 4, 5] and print the new list.

# doubled_numbers = list(map(lambda x: x * 2, [1, 2, 3, 4, 5]))
# print(doubled_numbers)  # Output: [2, 4, 6, 8, 10]

# #-------------------------------------------------------------------------------------------------------------------------------------------

# #5. Using map() and lambda, find the length of each word in ["apple", "kiwi", "banana"] and print the list of lengths.

# word_lengths = list(map(lambda word: len(word), ["apple", "kiwi", "banana"]))
# print(word_lengths)  # Output: [5, 4, 6]

# #-------------------------------------------------------------------------------------------------------------------------------------------

#6. Using filter() and lambda, print only the even numbers from the numbers 1 to 10.

# even_numbers = list(filter(lambda x: x % 2 == 0, range(1, 11)))
# print(even_numbers)  # Output: [2, 4, 6, 8, 10]

# #-------------------------------------------------------------------------------------------------------------------------------------------

# #7. Using filter() and lambda, print the names that start with the letter 'A' from ["Amit", "Ravi", "Anita", "Sonu"]. 

# names_starting_with_A = list(filter(lambda name: name.startswith('A'), ["Amit", "Ravi", "Anita", "Sonu"]))
# print(names_starting_with_A)  # Output: ['Amit', 'Anita']

# #-------------------------------------------------------------------------------------------------------------------------------------------

# #8. Using reduce() and lambda, find the sum of the list [10, 20, 30, 40] and print it.

# from functools import reduce

# sum_of_list = reduce(lambda x, y: x + y, [10, 20, 30, 40])
# print(sum_of_list)  # Output: 100

# #-------------------------------------------------------------------------------------------------------------------------------------------

# #9. Using reduce() and lambda, find the product of the list [1, 2, 3, 4, 5] and print it.

# from functools import reduce

# product_of_list = reduce(lambda x, y: x * y, [1, 2, 3, 4, 5])
# print(product_of_list)  # Output: 120

# #-------------------------------------------------------------------------------------------------------------------------------------------

# #10. From the numbers 1 to 10: first use filter() to keep the even numbers, then map() to square them, then reduce() to add them all. 
# #    Print the final answer.

# from functools import reduce

# even_numbers = list(filter(lambda x: x % 2 == 0, range(1, 11)))
# squared_numbers = list(map(lambda x: x ** 2, even_numbers))
# sum_of_squared = reduce(lambda x, y: x + y, squared_numbers)
# print(sum_of_squared)  # Output: 220

# #-------------------------------------------------------------------------------------------------------------------------------------------

# #11. Take a number from the user. Using the ternary operator, print "Positive" if it is 0 or more, otherwise print "Negative".

# number = float(input("Enter a number: "))
# result = "Positive" if number >= 0 else "Negative"
# print(result)

# #-------------------------------------------------------------------------------------------------------------------------------------------

# #12. Take age from the user. Using the ternary operator, print "Adult" if age is 18 or more, otherwise "Minor".

# age = int(input("Enter your age: "))
# result = "Adult" if age >= 18 else "Minor"
# print(result)

# #-------------------------------------------------------------------------------------------------------------------------------------------

# #13. Take two numbers from the user (one per line). Using the ternary operator, print the larger number.

# num1 = float(input("Enter the first number: "))
# num2 = float(input("Enter the second number: "))
# larger_number = num1 if num1 > num2 else num2
# print(larger_number)

# #-------------------------------------------------------------------------------------------------------------------------------------------

# #14. Take marks from the user. Store "Pass" in a variable called result if marks are 35 or more, otherwise "Fail" (use the ternary operator). 
# #    Print result.

# marks = float(input("Enter your marks: "))
# result = "Pass" if marks >= 35 else "Fail"
# print(result)

# #-------------------------------------------------------------------------------------------------------------------------------------------

# #15. Write a lambda function with a ternary operator that returns "Even" or "Odd". 
# #    Use map() to apply it on [1, 2, 3, 4, 5] and print the list.

# even_odd = list(map(lambda x: "Even" if x % 2 == 0 else "Odd", [1, 2, 3, 4, 5]))
# print(even_odd)  # Output: ['Odd', 'Even', 'Odd', 'Even', 'Odd']

# #-------------------------------------------------------------------------------------------------------------------------------------------

# #16. Write a function outer(x) that has a nested function inner(y) which returns x + y. outer should return inner. 
# #    Print the result of outer(10)(5).

# def outer(x):
#     def inner(y):
#         return x + y
#     return inner

# print(outer(10)(5))  # Output: 15

# #-------------------------------------------------------------------------------------------------------------------------------------------

# #17. Write a function make_multiplier(n) that returns a nested function which multiplies any number by n. 
# #    Create double (n=2) and triple (n=3), then print double(7) and triple(7).

# def make_multiplier(n):
#     def multiplier(x):
#         return n * x
#     return multiplier

# double = make_multiplier(2)
# triple = make_multiplier(3)

# print(double(7))  # Output: 14
# print(triple(7))  # Output: 21

# #-------------------------------------------------------------------------------------------------------------------------------------------

# #18. Write a function sum_of_squares(n) that contains a nested function square(x). 
# #    Use square() inside to return the sum of squares of 1 to n. Print sum_of_squares(3)

# def sum_of_squares(n):
#     def square(x):
#         return x ** 2
    
#     total = 0
#     for i in range(1, n + 1):
#         total += square(i)
#     return total

# print(sum_of_squares(3))  # Output: 14

# #-------------------------------------------------------------------------------------------------------------------------------------------