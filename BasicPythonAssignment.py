# Python Practice Questions

## Conditional Statements, Operators, Membership, Indexing & Slicing

#---------------------------------------------------------------------------------------------------#

### 1. Positive, Negative, or Zero

# CODE IS COMMENTED OUT BELOW, UNCOMMENT TO RUN........

# A = float(input("Enter a number: "))

# if A > 0:
#     print("Positive Number")
# elif A < 0:
#     print("Negative Number")
# else:
#     print("Zero")

#---------------------------------------------------------------------------------------------------#

### 2. Even or Odd

# CODE IS COMMENTED OUT BELOW, UNCOMMENT TO RUN........

# B = int(input("Enter an integer: "))

# if B % 2 == 0:
#     print("Even Number")
# else:
#     print("Odd Number")

#---------------------------------------------------------------------------------------------------#

### 3. Voting Eligibility

# CODE IS COMMENTED OUT BELOW, UNCOMMENT TO RUN........

# Age = int(input("Enter your age: "))

# if Age >= 18:
#     print("Eligible for Voting")
# else:
#     print("Not Eligible for Voting")

#---------------------------------------------------------------------------------------------------#

### 4. Greater Number

# Take two numbers from the user.

# CODE IS COMMENTED OUT BELOW, UNCOMMENT TO RUN........

# num1 = float(input("Enter the first number: "))
# num2 = float(input("Enter the second number: "))

# if num1 > num2:
#     print("First number is greater")
# elif num2 > num1:
#     print("Second number is greater")
# else:
#     print("Both numbers are equal")

#---------------------------------------------------------------------------------------------------#

### 5. Divisible by 5 and 10

# CODE IS COMMENTED OUT BELOW, UNCOMMENT TO RUN........

# C = int(input("Enter an integer: "))

# if C % 5 == 0 and C % 10 == 0:
#     print("Divisible by both 5 and 10")
# elif C % 5 == 0:
#     print("Divisible by 5")
# else:
#     print("Not divisible by 5 or 10")

#---------------------------------------------------------------------------------------------------#

### 6. Number in Range

# CODE IS COMMENTED OUT BELOW, UNCOMMENT TO RUN........

# D = int(input("Enter a number: "))

# if D >= 10 and D <= 50:
#     print("Number is in range")
# else:
#     print("Number is out of range")

#---------------------------------------------------------------------------------------------------#

### 7. Check Vowel

# CODE IS COMMENTED OUT BELOW, UNCOMMENT TO RUN........

# vowels = "aeiou"
# char = input("Enter a character: ")

# if char.lower() in vowels:
#     print("It is a vowel")
# else:
#     print("It is not a vowel")

#---------------------------------------------------------------------------------------------------#

### 8. Check Digit

# CODE IS COMMENTED OUT BELOW, UNCOMMENT TO RUN........

# digits = "0123456789"

# char = input("Enter a character: ")
# if char not in digits:
#     print("It is not a digit")
# else:
#     print("It is a digit")

#---------------------------------------------------------------------------------------------------#

### 9. Check Student Name

# CODE IS COMMENTED OUT BELOW, UNCOMMENT TO RUN........

# students = ["Anil", "Gaurav", "Ayush", "Nitin", "Rohit"]
# student_name = input("Enter a student name: ")

# if student_name in students:
#     print("Student is present")
# else:
#     print("Student is not present")

#---------------------------------------------------------------------------------------------------#

### 10. Check Restricted Word

# CODE IS COMMENTED OUT BELOW, UNCOMMENT TO RUN........

# word = input("Enter a word: ")
# restricted_words = ["spam", "scam", "fake"]

# if word in restricted_words:
#     print("This word is restricted")
# else:
#     print("This word is allowed")

#---------------------------------------------------------------------------------------------------#

### 11. Grade Calculator

# CODE IS COMMENTED OUT BELOW, UNCOMMENT TO RUN........

# marks = float(input("Enter the student's marks: "))

# if marks > 100 or marks < 0:
#     print("Invalid Marks")
# elif marks >= 90:
#     print("Grade: A")
# elif marks >= 80:
#     print("Grade: B")
# elif marks >= 70:
#     print("Grade: C")
# elif marks >= 60:
#     print("Grade: D")
# else:
#     print("Grade: Fail")

#---------------------------------------------------------------------------------------------------#

### 12. Temperature Checker

# CODE IS COMMENTED OUT BELOW, UNCOMMENT TO RUN........

# temperature = float(input("Enter the temperature in Celsius: "))

# if temperature > 40:
#     print("Very Hot")
# elif temperature >= 30:
#     print("Hot")
# elif temperature >= 20:
#     print("Normal")
# else:
#     print("Cold")

#---------------------------------------------------------------------------------------------------#

### 13. Simple Calculator

# CODE IS COMMENTED OUT BELOW, UNCOMMENT TO RUN........

# num1 = float(input("Enter the first number: "))
# num2 = float(input("Enter the second number: "))
# operator = input("Enter an operator (+, -, *, /): ")

# if operator == "+":
#     result = num1 + num2
#     print(f"Result: {result}")
# elif operator == "-":
#     result = num1 - num2
#     print(f"Result: {result}")
# elif operator == "*":
#     result = num1 * num2
#     print(f"Result: {result}")
# elif operator == "/":
#     if num2 != 0:
#         result = num1 / num2
#         print(f"Result: {result}")
#     else:
#         print("Error: Division by zero is not allowed.")
# else:
    # print("Invalid Operator")

#---------------------------------------------------------------------------------------------------#

### 14. Divisible by 3 and 5

# CODE IS COMMENTED OUT BELOW, UNCOMMENT TO RUN........

# number = int(input("Enter a number: "))

# if number % 3 == 0 and number % 5 == 0:
#     print("Divisible by both")
# elif number % 3 == 0:
#     print("Divisible by 3")
# elif number % 5 == 0:
#     print("Divisible by 5")
# else:
#     print("Not divisible by 3 or 5")

#---------------------------------------------------------------------------------------------------#

### 15. Age Category

# CODE IS COMMENTED OUT BELOW, UNCOMMENT TO RUN........

# age = int(input("Enter your age: "))

# if age < 0:
#     print("Invalid Age")
# elif age <= 12:
#     print("Category: Child")
# elif age <= 19:
#     print("Category: Teenager")
# elif age <= 59:
#     print("Category: Adult")
# else:
#     print("Category: Senior Citizen")

#---------------------------------------------------------------------------------------------------#

### 16. Login System

# CODE IS COMMENTED OUT BELOW, UNCOMMENT TO RUN........

# correct_username = "admin"
# correct_password = "1234"

# username = input("Enter username: ")
# password = input("Enter password: ")

# if username != correct_username:
#     print("Incorrect Username")
# else:
#     if password == correct_password:
#         print("Login Successful")
#     else:
#         print("Incorrect Password")

#---------------------------------------------------------------------------------------------------#

### 17. ATM Withdrawal

# CODE IS COMMENTED OUT BELOW, UNCOMMENT TO RUN........

# balance = float(input("Enter your account balance: "))
# withdrawal_amount = float(input("Enter the withdrawal amount: "))

# if withdrawal_amount > 0:
#     if withdrawal_amount <= balance:
#         print("Withdrawal Successful")
#     else:
#         print("Insufficient Balance")
# else:
#     print("Invalid Amount")

#---------------------------------------------------------------------------------------------------#

### 18. Student Result

# CODE IS COMMENTED OUT BELOW, UNCOMMENT TO RUN........

# marks = float(input("Enter the student's marks: "))
# attendance = float(input("Enter the student's attendance percentage: "))

# if attendance >= 75:
#     if marks >= 40:
#         print("Pass")
#     else:
#         print("Fail")
# else:
#     print("Not Eligible due to Low Attendance")

#---------------------------------------------------------------------------------------------------#

### 19. Shopping Discount

# CODE IS COMMENTED OUT BELOW, UNCOMMENT TO RUN........

# shopping_amount = float(input("Enter the shopping amount: "))

# if shopping_amount >= 5000:
#     discount = 0.20
# elif shopping_amount >= 3000:
#     discount = 0.15
# elif shopping_amount >= 1000:
#     discount = 0.10
# else:
#     discount = 0

# discount_amount = shopping_amount * discount
# final_amount = shopping_amount - discount_amount

# print(f"Discount Amount: ₹{discount_amount:.2f}")     # ".2f IS USED TO FORMAT THE NUMBER TO 2 DECIMAL PLACES"
# print(f"Final Amount: ₹{final_amount:.2f}")    # ".2f IS USED TO FORMAT THE NUMBER TO 2 DECIMAL PLACES"

#---------------------------------------------------------------------------------------------------#

### 20. Username Validation

# CODE IS COMMENTED OUT BELOW, UNCOMMENT TO RUN........

# existing_users = ["rajat", "anil", "gaurav", "rohit"]
# username = input("Enter a username: ")

# if username in existing_users:
#     print("Username already exists")
# else:
#     print("Username is available")

#---------------------------------------------------------------------------------------------------#

### 21. Add Value Using `+=`

# CODE IS COMMENTED OUT BELOW, UNCOMMENT TO RUN........

# x = 10
# x += 5
# print(x)  # Output: 15

#---------------------------------------------------------------------------------------------------#

### 22. Subtract Value Using `-=`

# CODE IS COMMENTED OUT BELOW, UNCOMMENT TO RUN........

# balance = 1000
# balance -= 250
# print(balance)  # Output: 750

#---------------------------------------------------------------------------------------------------#

### 23. Calculate Total Marks

# CODE IS COMMENTED OUT BELOW, UNCOMMENT TO RUN........

# total = 0
# maths = float(input("Enter marks for Maths: "))
# python = float(input("Enter marks for Python: "))
# english = float(input("Enter marks for English: "))

# total += maths
# total += python
# total += english
# print(f"Total = {total}")

#---------------------------------------------------------------------------------------------------#

### 24. Shopping Cart Update

# CODE IS COMMENTED OUT BELOW, UNCOMMENT TO RUN........

# total = 500
# total += 250  # Adding another product worth 250
# total -= 100  # Applying a discount of 100
# print(f"Final Amount: ₹{total:.2f}")

#---------------------------------------------------------------------------------------------------#

### 25. Update and Compare

# CODE IS COMMENTED OUT BELOW, UNCOMMENT TO RUN........

# number = 10
# number += 5  # Step 1: Add 5 to number
# if number == 15:  # Step 2: Check if the updated number is equal to 15
#     print("Correct")  # Step 3: Print "Correct" if the condition is true
# else:
#     print("Incorrect")  # Step 4: Print "Incorrect" if the condition is false

#---------------------------------------------------------------------------------------------------#
