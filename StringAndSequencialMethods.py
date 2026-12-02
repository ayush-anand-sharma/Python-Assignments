# # STRING AND SEQUENTIAL METHODS:

# #------------------------------------------------------------------------------------------------------------------------------------------

# # 1. Take s = "python programming". Use upper(), lower(), title(), capitalize() and swapcase() and print the result of each.

# s = "python programming"
# print(s.upper())
# print(s.lower())
# print(s.title())
# print(s.capitalize())
# print(s.swapcase())

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 2. For s = "Programming", print the length using len(), the first character, the last character, s[0:4], s[-3:] and s[::2].

# s = "Programming"
# print(len(s))
# print(s[0])
# print(s[-1])
# print(s[0:4])
# print(s[-3:])
# print(s[::2])

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 3. Reverse the string "Python" using slicing and print it.

# s = "Python"
# print(s[::-1])

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 4. Use strip(), lstrip() and rstrip() on the string " hello ". Print the length before and after using len().

# s = " hello "
# print(len(s))
# print(len(s.strip()))
# print(len(s.lstrip()))
# print(len(s.rstrip()))

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 5. Use replace() to change every "a" to "@" in "banana". Then replace only the first 2 occurrences using the count argument.

# s = "banana"
# print(s.replace("a", "@"))
# print(s.replace("a", "@", 2))

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 6. Use split() on "apple,banana,mango" with a comma. Then split the sentence "I love Python programming" by spaces and count the number of words.

# s1 = "apple,banana,mango"
# print(s1.split(","))

# s2 = "I love Python programming"
# print(s2.split(" "))
# print(len(s2.split(" ")))

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 7. Use join() to join the list ["Python", "is", "easy"] with a space, and then with a hyphen.

# list1 = ["Python", "is", "easy"]
# print(" ".join(list1))
# print("-".join(list1))

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 8. Use find() and index() to search for "o" in "hello world". What do both return when the character is not present? Also use rfind() to get the last position of "o".

# s = "hello world"
# print(s.find("o"))  # returns the index of first occurrence of "o"
# print(s.index("o"))  # returns the index of first occurrence of "o"
# print(s.rfind("o"))  # returns the index of last occurrence of "o"

# #------------------------------------------------------------------------------------------------------------------------------------------

# # 9. Use count() to count the letter "a" and the substring "an" in "banana".

# s = "banana"
# print(s.count("a"))  # counts occurrences of "a"
# print(s.count("an"))  # counts occurrences of "an"

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 10. Use startswith() and endswith() to check if the filename "report.pdf" ends with ".pdf" and starts with "rep".

# filename = "report.pdf"
# print(filename.startswith("rep"))  # checks if filename starts with "rep"
# print(filename.endswith(".pdf"))  # checks if filename ends with ".pdf"

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 11. Use isalpha(), isdigit(), isalnum() and isspace() on these strings and print the results: 
# # a = "Python" 
# # b = "12345" 
# # c = "Python3" 
# # d = "  "

# print("Python".isalpha())  # True, all characters are alphabetic
# print("12345".isdigit())  # True, all characters are digits
# print("Python3".isalnum())  # True, all characters are alphanumeric
# print("  ".isspace())  # True, all characters are whitespace

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 12. Use isupper() and islower() on "HELLO", "hello" and "Hello".

# print("HELLO".isupper())  # True, all characters are uppercase
# print("hello".islower())  # True, all characters are lowercase
# print("Hello".islower())  # False, not all characters are lowercase

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 13. Use center() to place "Hi" in the middle of width 10 using "*". Use zfill() to make "42" a 5 digit number like 00042.

# print("Hi".center(10, "*"))
# print("42".zfill(5))

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 14. Use partition() on "name=Riya" with "=" and print the three parts. Use splitlines() on a string that has two lines.

# print("name=Riya".partition("="))
# print("Line 1\nLine 2".splitlines())

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 15. Print My name is Riya and I am 20 years old using format() and then using an f-string, with the variables name and age.

# name = "Riya"
# age = 20
# print("My name is {} and I am {} years old.".format(name, age))
# print(f"My name is {name} and I am {age} years old.")

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 16. Try to change the first letter of s = "hello" using s[0] = "J". Write the error and explain why strings are immutable. 
# #     Then show the correct way to get "Jello".

# s = "hello"
# s[0] = "J"  # This will raise an error: TypeError: 'str' object does not support item assignment
# # Explanation: Strings in Python are immutable, meaning that once a string is created, it cannot be changed. 
# # To create a new string with the desired change, you can concatenate or use slicing.

# # Correct way to get "Jello":
# s = "hello"
# s = "J" + s[1:]  # Concatenate "J" with the rest of the string
# print(s)  # Output: "Jello"

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 17. Write a program to check whether a string is a palindrome (for example madam, level).

# a = "madam"
# b = "level"
# if a == a[::-1]:
#     print(f"{a} is a palindrome")
# else:
#     print(f"{a} is not a palindrome")
# if b == b[::-1]:
#     print(f"{b} is a palindrome")
# else:
#     print(f"{b} is not a palindrome")

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 18. Count the number of vowels and consonants in a string entered by the user.

# user_string = input("Enter a string: ")
# string_lower = user_string.lower()
# vowels = "aeiou"
# vowel_count = 0
# consonant_count = 0

# for char in string_lower:
#     if char in vowels:
#         vowel_count += 1
#     elif char.isalpha():
#         consonant_count += 1

# print(f"Number of vowels: {vowel_count}")
# print(f"Number of consonants: {consonant_count}")

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 19. Check whether two strings are anagrams of each other (for example listen and silent).

# str1 = "listen"
# str2 = "silent"
# if sorted(str1) == sorted(str2):
#     print(f"{str1} and {str2} are anagrams.")
# else:
#     print(f"{str1} and {str2} are not anagrams.")

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 20. Reverse each word of a sentence but keep the word order the same. Example: hello world becomes olleh dlrow.

# sentence = "hello world"
# for word in sentence.split():
#     print(word[::-1], end=" ")

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 21. Count the number of uppercase letters, lowercase letters, digits and spaces in a string.

# user_string = input("Enter a string: ")
# uppercase_count = 0
# lowercase_count = 0
# digit_count = 0
# space_count = 0

# for char in user_string:
#     if char.isupper():
#         uppercase_count += 1
#     elif char.islower():
#         lowercase_count += 1
#     elif char.isdigit():
#         digit_count += 1
#     elif char.isspace():
#         space_count += 1

# print(f"Number of uppercase letters: {uppercase_count}")
# print(f"Number of lowercase letters: {lowercase_count}")
# print(f"Number of digits: {digit_count}")
# print(f"Number of spaces: {space_count}")

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 22. Create a list fruits = ["apple", "banana", "mango"]. Use append() to add "orange" at the end and print the list.

# fruits = ["apple", "banana", "mango"]
# fruits.append("orange")
# print(fruits)

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 23. Use insert() to add "grapes" at index 1 in the list fruits. Print the list.

# fruits.insert(1, "grapes")
# print(fruits)

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 24. Given a = [1, 2, 3] and b = [4, 5, 6], use extend() to add all elements of b into a. What is the difference between append() and extend()? Show with an example.

# a = [1, 2, 3]
# b = [4, 5, 6]
# a.extend(b)
# print(a)

# # Difference between append() and extend():
# # append() adds its argument as a single element to the end of a list, while extend() iterates over its argument adding each element to the list, extending the list.
# list1 = [1, 2, 3]
# list2 = [4, 5, 6]
# list1.append(list2)
# print(list1)

# #------------------------------------------------------------------------------------------------------------------------------------------

# # 25. Use remove() to delete the value 30 from nums = [10, 20, 30, 40]. What happens if you try to remove a value that is not in the list?

# nums = [10, 20, 30, 40]
# nums.remove(30)
# print(nums)
# # If you try to remove a value that is not in the list, it will raise a ValueError.

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 26. Use pop() in two ways: without an index and with an index. Print the removed element each time. 
# # nums = [5, 10, 15, 20, 25]

# nums = [5, 10, 15, 20, 25]
# removed_element = nums.pop()  # Removes the last element
# print(f"Removed element (without index): {removed_element}")
# removed_element_with_index = nums.pop(1)  # Removes the element at index 1

# #------------------------------------------------------------------------------------------------------------------------------------------

# # 27. Use index() to find the position of "banana" in a list. Then use count() to count how many times 2 appears in [1, 2, 2, 3, 2].

# fruits = ["apple", "banana", "mango"]
# banana_index = fruits.index("banana")
# print(f"Position of 'banana': {banana_index}")

# numbers = [1, 2, 2, 3, 2]
# two_count = numbers.count(2)
# print(f"Number of times 2 appears: {two_count}")

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 28. Sort the list [45, 12, 78, 3, 56] in ascending order using sort(), then in descending order using sort(reverse=True).

# numbers = [45, 12, 78, 3, 56]
# numbers.sort()  # Sort in ascending order
# print(f"Sorted in ascending order: {numbers}")
# numbers.sort(reverse=True)  # Sort in descending order
# print(f"Sorted in descending order: {numbers}")

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 29.Use reverse() to reverse a list. Also write one line to find the difference between sort() and sorted().

# fruits = ["apple", "banana", "mango"]
# fruits.reverse()
# print(f"Reversed list: {fruits}")

# # The difference between sort() and sorted():
# # sort() modifies the original list in place, while sorted() returns a new sorted list and leaves the original list unchanged.
# original_list = [45, 12, 78, 3, 56]
# sorted_list = sorted(original_list)
# print(f"Original list: {original_list}")
# print(f"Sorted list: {sorted_list}")   

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 30. Use copy() to make a copy of a list. Change the copy and show that the original list is not changed. Then show what happens when you use b = a instead.

# original_list = [1, 2, 3, 4, 5]
# copy_list = original_list.copy()
# copy_list[0] = 10
# print(f"Original list: {original_list}")
# print(f"Copy list: {copy_list}")

# # When you use b = a, both variables point to the same list in memory.
# a = [1, 2, 3, 4, 5]
# b = a
# b[0] = 10
# print(f"List a: {a}")
# print(f"List b: {b}") 

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 31. Use clear() to empty a list and print it. Predict the output of the code below and explain it: 
# # x = [1, 2, 3] 
# # print(x.append(4)) 
# # print(x)

# x = [1, 2, 3]
# print(x.append(4))
# print(x)
# # The output of x.append(4) will be None because the append() method modifies the list in place and does not return any value.

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 32. Create a tuple t = (10, 20, 30, 20, 40, 20). Use count() to find how many times 20 appears.

# t = (10, 20, 30, 20, 40, 20)
# count_20 = t.count(20)
# print(f"Number of times 20 appears in the tuple: {count_20}")

# #-----------------------------------------------------------------------------------------------------------------------------------------  

# # 33. Use index() to find the position of 30 in the tuple above. What error comes if the value is not present?

# t = (10, 20, 30, 20, 40, 20)
# position_30 = t.index(30)
# print(f"Position of 30 in the tuple: {position_30}")
# # If the value is not present, it will raise a ValueError.

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 34. Try to change the first element of a tuple. Write the error you get and explain why tuples are called immutable.

# t = (10, 20, 30, 20, 40, 20)
# t[0] = 100  # This will raise an error: TypeError: 'tuple' object does not support item assignment
# # Tuples are called immutable because once they are created, their elements cannot be changed. This is why attempting to modify a tuple results in a TypeError.

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 35. Use len(), min(), max() and sum() on the tuple (4, 9, 1, 7, 3).

# t = (4, 9, 1, 7, 3)
# print(f"Length of tuple: {len(t)}")
# print(f"Minimum value in tuple: {min(t)}")
# print(f"Maximum value in tuple: {max(t)}")
# print(f"Sum of values in tuple: {sum(t)}")

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 36. Do tuple unpacking: assign student = ("Riya", 20, "BCA") to three variables name, age, course and print them.

# student = ("Riya", 20, "BCA")
# name, age, course = student
# print(f"Name: {name}, Age: {age}, Course: {course}")

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 37. A tuple cannot be changed. Show how to add an element to a tuple by converting it to a list, using append(), and converting it back to a tuple.

# t = (10, 20, 30)
# t_list = list(t)
# t_list.append(40)
# t = tuple(t_list)
# print(f"Tuple after adding an element: {t}")

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 38. Join two tuples (1, 2, 3) and (4, 5) using +. Repeat the tuple ("Hi",) three times using *. What is the type of (5) and (5,)?

# t1 = (1, 2, 3)
# t2 = (4, 5)
# joined_tuple = t1 + t2
# repeated_tuple = ("Hi",) * 3
# print(f"Joined tuple: {joined_tuple}")
# print(f"Repeated tuple: {repeated_tuple}")
# print(f"Type of (5): {type((5))}") # It will be an int because there is no comma.
# print(f"Type of (5,): {type((5,))}") # It will be a tuple because of the comma.

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 39. Remove duplicates from the list [1, 2, 2, 3, 4, 4, 5] using a set. Print the result.

# list_with_duplicates = [1, 2, 2, 3, 4, 4, 5]
# unique_set = set(list_with_duplicates)
# print(f"List after removing duplicates: {list(unique_set)}")

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 40. Create an empty set s. Use add() to add 10, 20 and 30. What happens if you add 20 again?

# s = set()
# s.add(10)
# s.add(20)
# s.add(30)
# print(f"Set after adding elements: {s}")
# s.add(20)  # This will not add 20 again because sets only contain unique elements
# print(f"Set after trying to add 20 again: {s}")

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 41. Use update() to add multiple elements [40, 50, 60] into a set. Print the set.

# s.update([40, 50, 60])
# print(f"Set after updating with multiple elements: {s}")

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 42. Use remove() and discard() to delete an element that is not present in the set. Which one gives an error?

# s.remove(100)  # This will give a KeyError because 100 is not in the set
# s.discard(100)  # This will not give an error, it will simply do nothing

# #-----------------------------------------------------------------------------------------------------------------------------------------

# # 43. Use pop() on a set and print the removed element. Why can we not say which element will be removed? Then use clear() to empty the set.

# s = {1,2 ,3, 4}
# s.pop() # We can't say which element will be removed because set is unordered.
# print(s)
# s.clear() # This will create an empty set with set().
# print(s) 

# #-------------------------------------------------------------------------------------------------------------------------------------------

# # 44. For A = {1, 2, 3, 4} and B = {3, 4, 5, 6}, find the union() and intersection(). Also show the same using the operators | and &.

# a = {1,2,3,4}
# b = {3,4,5,6}
# print(a | b) # It's the operation used for union.
# print (a & b) # It's the operation used for intersection.

# #-------------------------------------------------------------------------------------------------------------------------------------------

# # 45. For the same sets A and B, find difference() (A - B and B - A) and symmetric_difference().

# a = {1,2,3,4}
# b = {3,4,5,6}
# print(a-b)
# print(b-a)
# print(a^b)

# #-------------------------------------------------------------------------------------------------------------------------------------------

# # 46. Use issubset(), issuperset() and isdisjoint() on these sets and print the result: 
# #       x = {1, 2} 
# #       y = {1, 2, 3, 4} 
# #       z = {8, 9}

# x = {1,2}
# y = {1,2,3,4}
# z = {8,9}
# print(x.issubset(y))
# print(y.issuperset(x))
# print(z.isdisjoint(y)) # Disjoint means all sets doesn't have a single common element.

# #-------------------------------------------------------------------------------------------------------------------------------------------

# # 47. Create a dictionary student = {"name": "Amit", "age": 20, "course": "BCA"}. Print the value of "name" using square brackets and using get().

# student = {"name": "Amit", "age": 20, "course": "BCA"}

# # Using square brackets
# print(student["name"])
# # Using get()
# print(student.get("name"))

# #-------------------------------------------------------------------------------------------------------------------------------------------

# # 48. What is the difference between student["city"] and student.get("city")? Also use get("city", "Not Found") with a default value.

# student = {"name": "Amit", "age": 20, "course": "BCA"}
# print(student["name"])
# print(student.get("name"))
# print(student.get("city", "Not Found"))

# #-------------------------------------------------------------------------------------------------------------------------------------------

# # 49. Use keys(), values() and items() on the dictionary and print the result of each.

# student = {"name": "Amit", "age": 20, "course": "BCA"}
# print(student.keys())
# print(student.values())
# print(student.items())

# #-------------------------------------------------------------------------------------------------------------------------------------------

# # 50. Loop through a dictionary using items() and print each key and value in the format key : value.

# student = {"name": "Amit", "age": 20, "course": "BCA"}
# for key, value in student.items():
#     print(f"{key} : {value}")

# #-------------------------------------------------------------------------------------------------------------------------------------------

# # 51. Use update() to add a new key "city": "Jaipur" and to change the age to 21 in the same dictionary.

# student = {"name": "Amit", "age": 20, "course": "BCA"}
# student.update({"city": "Jaipur", "age": 21})
# print(student)

# #-------------------------------------------------------------------------------------------------------------------------------------------

# # 52. Use pop() to remove the key "course" and print the removed value. Use popitem() to remove the last inserted item. Also remove a key using the del keyword.

# student = {"name": "Amit", "age": 20, "course": "BCA", "city": "Jaipur"}
# removed_course = student.pop("course")
# print(f"Removed course: {removed_course}")
# print(student)
# print(f"Removed last item: {student.popitem()}")
# del student["age"]
# print(student)

# #-------------------------------------------------------------------------------------------------------------------------------------------

# # 53. Use setdefault() to add the key "country" with value "India" only if it is not present. What does it return if the key already exists?

# student = {"name": "Amit", "age": 20, "course": "BCA", "city": "Jaipur"}
# # Using setdefault() to add "country" if not present
# country = student.setdefault("country", "India")
# print(f"Country: {country}")
# print(student)
# # If the key already exists, setdefault() returns the existing value for that key.

# #-------------------------------------------------------------------------------------------------------------------------------------------

# # 54. Create a dictionary from the list ["a", "b", "c"] with the value 0 for every key using fromkeys().

# keys_list = ["a", "b", "c"]
# student = dict.fromkeys(keys_list, 0)
# print(student)

# #-------------------------------------------------------------------------------------------------------------------------------------------

# 55. Use copy() to copy a dictionary and clear() to empty the original. Check that the copy is still safe.

# dictA = {"name": "Amit", "age": 20, "course": "BCA"}
# dictB = dictA.copy()
# dictA.clear()
# print(f"Original dictionary (after clear): {dictA}")
# print(f"Copy of the dictionary: {dictB}")

# #--------------------------------------------------------------------------------------------------------------------------------------------

# # 56. Write a program that takes a list of numbers, removes duplicates using a set, sorts the result, and prints it.

# numbers = [4, 2, 5, 2, 3, 4, 1]
# unique_numbers = sorted(set(numbers))
# print(unique_numbers)

# #--------------------------------------------------------------------------------------------------------------------------------------------

# # 57. Count how many times each character appears in the string "programming" using a dictionary and the get() method.

# text = "programming"
# char_count = {}
# for char in text:
#     char_count[char] = char_count.get(char, 0) + 1
# print(char_count)

# #--------------------------------------------------------------------------------------------------------------------------------------------

# # 58. Write a program to find the common elements and the unique elements between two lists using set methods.

# list1 = [1, 2, 3, 4, 5]
# list2 = [4, 5, 6, 7, 8]
# common_elements = set(list1) & set(list2)
# unique_elements = set(list1) ^ set(list2)
# print(f"Common elements: {common_elements}")
# print(f"Unique elements: {unique_elements}")

# #---------------------------------------------------------------------------------------------------------------------------------------------

# # 59. Given two lists keys = ["name", "age", "city"] and values = ["Riya", 21, "Delhi"], create a dictionary from them.

# keys = ["name", "age", "city"]
# values = ["Riya", 21, "Delhi"]
# student = dict(zip(keys, values))
# print(student)

# #---------------------------------------------------------------------------------------------------------------------------------------------

# # 60. Complete the table: write which of str, list, tuple, set, dict is ordered, mutable, and allows duplicate elements. Give one example of each.

# # |-----------|---------|---------|-------------------|
# # | Data Type | Ordered | Mutable | Allows Duplicates |
# # |-----------|---------|---------|-------------------|
# # | str       | Yes     | No      | Yes               |
# # | list      | Yes     | Yes     | Yes               |
# # | tuple     | Yes     | No      | Yes               |
# # | set       | No      | Yes     | No                |
# # | dict      | Yes     | Yes     | No                |
# # |-----------|---------|---------|-------------------|

# #-------------------------------------------------------------------------------------------------------------------------------------------