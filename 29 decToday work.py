# Q1. Even and Odd Numbers
#  - Given a list of numbers, print all even numbers.
#  - Print all odd numbers.
#  - Count total even and odd numbers.
numbers = [12, 7, 18, 25, 30, 9, 44, 51]
even_count=0
odd_count=0
for num in numbers:
    if num%2==0:
        print(num,"Even Number")
        even_count +=1
    else:
         print(num,"Odd Number")
         odd_count +=1
print(even_count,"Total even_count",)
print(odd_count,"Total odd_count",)
# Find the Largest and Smallest Number
# Tasks:
# 1. Find the largest number using max().
# 2. Find the smallest number using min().
# 3. Calculate the sum of all numbers using sum().
# numbers = [45, 12, 89, 23, 67, 5, 100]
# print("Largest number is:",max(numbers))
# print("Smallest numbr is:",min(numbers))
# print("Total Sum is:", sum(numbers))

# Tuple (3 Problems)
# Q1. Count Repeated Items
# - Count how many times "Red" appears.
# - Count how many times "Blue" appears.
# - Find the index of "Green".
# colors=("Red","Blue","Green","Red","Yellow","Blue","Red")
# print("How many times times blue appear",colors.count("Blue"))
# print("How many times Red appers",colors.count("Red"))
# print("index of green is", colors.index("Green"))
# Find Maximum and Minimum
# Tasks:
# 1. Find the highest marks.
# 2. Find the lowest marks.
# 3. Calculate the total marks
# marks = (78, 90, 45, 88, 67, 95, 56)
# print("Highest marks:",max(marks))
# print("Lowest marks", min(marks))
# print("Total numbers are", sum(marks))
# Convert Tuple into List

# Tasks:
# 1. Convert the tuple into a list.
# 2. Add "Java" and "C++" to the list.
# 3. Convert the updated list back into a tuple and print it.
# subjects = ("Python", "Database", "English")
# my_list=list(subjects)
# my_list.append("java")
# my_list.append("C++")
# subjects=tuple(my_list)
# print(subjects)
#set and their practice
# set1 = {10, 20, 30, 40, 50}
# set2 = {30, 40, 50, 60, 70}
# print("common", set1.intersection(set2))
# print("Union", set1.union(set2))
# print("Difference", set1.difference(set2))
# Given:
# A = {"Apple", "Mango", "Banana"}
# B = {"Mango", "Orange", "Grapes"}


# Tasks:
# 1. Add "Pineapple" to set A.
# 2. Remove "Banana" from set A.
# 3. Check whether "Mango" exists in set A using in.
# A.add("Pineapple")
# A.remove("Banana")
# print(A)
#   Check whether "Mango" exists in set A using in.
#iska ek task ni aata in wala
# Question: Given a dictionary of students and their marks:

# Perform these tasks:
# 1. Print all student names using a for loop.
# 2. Print students who scored more than 70.
# 3. Calculate average marks.
# students= {
# "Nimra": 69,
# "Arsalan": 75,
# "Usman" : 80,
#  "Maria" : 45,
# "Tayyaba" : 40
# }
# for key in students:
#     print(key)
# for key,marks in students.items():
#  if marks>70:
#     print(key,marks)
# #Average marks
# Total=sum(students.values())
# Average=Total/len(students)
# print("Average is:",Average)

# Perform these tasks:
# 1. Print all product names and prices using items().
# 2. Update Mobile price to 55000.
# 3. Add a new product Monitor with price 25000.
# 4. Count total products
# products = {
#      "Laptop": 80000,
#      "Mobile": 50000,
#      "Keyboard": 3000,
#      "Mouse": 1500
#  }
# products["Mobile"]= 55000
# products["Monitor"]= 25000
# for item,prices in products.items():
#     print(item,prices)

# print("Total Products",len(products))
#YE QUESTIONS NI AATY DIMAGH LAGA K BHI NI AATY
#  Remove Duplicates
# - Remove duplicate elements from a list.
# - Print the updated list.
# - Count the unique elements. ye nahi aata
# Question: Given a list of fruits:
# fruits = ["Apple", "Mango", "Apple", "Banana", "Mango", "Apple"]


# Perform these tasks:
# 1. Create an empty dictionary.
# 2. Use a for loop to count how many times each fruit appears.
# 3. Print the final dictionary.

# Q2. Remove Duplicates

# Given:
# numbers = [10, 20, 10, 30, 40, 20, 50, 30]
# Tasks:
# 1. Convert the list into a set.
# 2. Print the set.
# 3. Find the total unique numbers using len().

