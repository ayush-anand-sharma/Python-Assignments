# Loop Assignment :-

#---------------------------------------------------------------------------------------------------#

# Code for pattern printing

# n = int(input("Enter a number: "))
# for i in range(n):
#     print("* "*n)

#---------------------------------------------------------------------------------------------------#

# Code for pyramid pattern printing

# n = int(input("Enter the number of rows for the pyramid: "))
# for i in range(1,n+1):
#     print( "* "*i)

#---------------------------------------------------------------------------------------------------#

# Code for inverse pyramid pattern printing

# n = int(input("Enter the number: "))
# for i in range(n):
#     print("* "*(n-i))

#---------------------------------------------------------------------------------------------------#

# Code for Right side pyramid pattern printing

# n = int(input("Enter the number of rows : "))
# for i in range (1,n+1):
#     print(("  "*(n-i))+("* "*i))

#---------------------------------------------------------------------------------------------------#

# Code for Right side inverse pyramid pattern printing

# n = int(input("Enter the number of rows : "))
# for i in range (n,0,-1):
#     print(("  "*(n-i))+("* "*i))

#---------------------------------------------------------------------------------------------------#

# Code for straight pyramid pattern printing

# n = int(input("Enter the number of rows for the pyramid: "))
# for i in range(1, n + 1):
#     print(" " * (n - i) + "* " * i)

#---------------------------------------------------------------------------------------------------#

# Code for inverse straight pyramid pattern printing

# n = int(input("Enter the number of rows for the reverse pyramid: "))
# for i in range(n):
#     print(" " * i + "* " * (n-i))

#---------------------------------------------------------------------------------------------------#

# Code for diamond pattern printing

# n = int(input("Enter the number of rows for the pyramid: "))
# for i in range(1, n + 1):
#     print(" " * (n-i) + "* " * i)
# for i in range(n):
#     print(" " * i + "* " * (n-i))

#---------------------------------------------------------------------------------------------------#

# Code for christmas tree pattern printing

# n = int(input("Enter the number of rows for the Christmas tree: "))
# # Upper part of the tree
# for i in range(1, n + 1):
#     print(" " * (n - i) + "* " * i)
# # Trunk of the tree
# for i in range(2):
#     print(" "*(n//2)+"* "*(n//2+1))

#---------------------------------------------------------------------------------------------------#

# Code to print Similar alphabets in single row

# n = int(input("Enter the number of rows :"))
# for i in range(n):
#     print((chr(65+i)+" ")*n)

#---------------------------------------------------------------------------------------------------#


# Code to print Similar alphabets in single row in revrse order

# n = int(input("Enter the number of rows :"))
# for i in range(n):
#     print((chr(64+(n-i))+" ")*n)


# #                                           OR                                                              

# n = int(input("Enter the number of rows : "))
# for i in range(n,0,-1):
#     print((chr(64+i)+" ")*n)

#--------------------------------------------------------------------------------------------------#

# Code to print chars in series in both rows and coloumns.

# n = int(input("Enter the number of rows and coloumns : "))
# for i in range (n):
#     for j in range(n):
#         print(chr(65+j), end=" ")
#     print()

#--------------------------------------------------------------------------------------------------#

# Code to print chars in sequence in rows and pyramid by coloumn.

# n = int(input("Enter the number of rows : "))
# for i in range(1,n+1):
#     for j in range(i):
#         print(chr(65+j),end=" ")
#     print()

#--------------------------------------------------------------------------------------------------#

# Code to print chars in sequence in rows and inverse pyramid by coloumn.

# n = int(input("Enter the number of rows : "))
# for i in range(n,0,-1):
#     for j in range(i):
#         print(chr(65+j),end=" ")
#     print()

#--------------------------------------------------------------------------------------------------#

# Code to print the alphabets into pyraid pattern.

# n = int(input("Enter the number of rows and coloumns : "))
# for i in range (n):
#     for j in range(0,i+1):
#         print(chr(65+j), end=" ")
#     print()

#--------------------------------------------------------------------------------------------------#

# Code to print numbers in both rows and coloumns.

# n = int(input("Enter the numbers : "))
# for i in range(n):
#     for j in range(n):
#         print((j+1),end=" ")
#     print()

#--------------------------------------------------------------------------------------------------#

# Code to print the numbers into pyramid pattern.

# n = int(input("Enter the number of rows and coloumns : "))
# for i in range (1,n+1):
#     for j in range(i):
#         print((j+1), end=" ")
#     print()

#--------------------------------------------------------------------------------------------------#

# Code to print the numbers into inverse pyramid pattern.

# n = int(input("Enter the number of rows and coloumns : "))
# for i in range (n,0,-1):
#     for j in range(i):
#         print((j+1), end=" ")
#     print()

#--------------------------------------------------------------------------------------------------#

# Code to print the alphabets into Diamond pattern.

# n = int(input("Enter the number of rows and coloumns : "))
# for i in range (1,n+1):
#     print((" "*(n-i))+((" "+chr(64+i))*i))
# for i in range (n,0,-1):
#     print((" "*(n-i))+((" "+chr(64+i))*i))

#--------------------------------------------------------------------------------------------------#

# Code to print alphabets sequence in each row and coloumn in pyramid pattern.

# n = int(input("Enter the number of rows and coloumns : "))
# for i in range (1,n+1):
#     print((" "*(n-i)), end="")
#     for j in range (1,i+1):
#         print(" "+chr(64+j), end="")
#     print()

#--------------------------------------------------------------------------------------------------#    

# Code to print alphabets sequence in each row and coloumn in inverse pyramid pattern.

# n = int(input("Enter the number of rows and coloumns : "))
# for i in range (n,0,-1):
#     print((" "*(n-i)), end="")
#     for j in range (1,i+1):
#         print(" "+chr(64+j), end="")
#     print()

#--------------------------------------------------------------------------------------------------#

# Code to print numbers sequence in each row and coloumn in pyramid pattern.

# n = int(input("Enter the number of rows and coloumns : "))
# for i in range (1,n+1):
#     print((" "*(n-i)), end="")
#     for j in range (1,i+1):
#         print(" "+str(j), end="")
#     print()

#--------------------------------------------------------------------------------------------------#

# Code to print inverse numbers sequence in each row and coloumn in inverse pyramid pattern.

# n = int(input("Enter the number of rows and coloumns : "))
# for i in range (n,0,-1):
#     print((" "*(n-i)), end="")
#     for j in range (i):
#         print(" "+str(n-j), end="")
#     print()

#--------------------------------------------------------------------------------------------------#

# Code to print number sequences in each row and column in pyramid pattern using single loop.

# n = int(input("Enter the number of rows and coloumns : "))
# for i in range(1, n + 1):
#     print(*range(1, i + 1))

#--------------------------------------------------------------------------------------------------#

# Code for christmas tree pattern printing using numbers

# n = int(input("Enter the number of rows for the Christmas tree: "))
# # Upper part of the tree
# for i in range(1,n+1):
#     print(" "*(n - i)+((" "+str(i))*i))
# # Trunk of the tree
# for i in range(2):
#     print(" "*(n//2)+(" "+str(n//2+1))*(n//2))

#--------------------------------------------------------------------------------------------------#

# Code for Half Diamond pattern printing:

# n = int(input("Enter the nmber : "))
# for i in range(1,n+1):
#     print(" *"*i)
# for i in range(n-1,0,-1):
#     print(" *"*i)

#--------------------------------------------------------------------------------------------------#

# Code for printing numbers in a row in a pyramid pattern but every number isn't repeated in the same row.

# n = int(input("Enter the number of rows for the pyramid: "))
# num = 1
# for i in range(1, n + 1):
#     for j in range(i):
#         print(num, end=" ")
#         num += 1
#     print()

#--------------------------------------------------------------------------------------------------# 

