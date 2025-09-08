"""Task 1: Set Intersection
Write Python code to find and print the intersection of the following two sets:
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
# Your code here
# Output should be: {4, 5}"""

# set1 = {1, 2, 3, 4, 5}
# set2 = {4, 5, 6, 7, 8}
# reslut=set1.intersection(set2)
# print(reslut)

"""Task 2: Set Union
Write Python code to find and print the union of the following two sets:
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
# Your code here
# Output should be: {1, 2, 3, 4, 5, 6, 7, 8}"""

# set1 = {1, 2, 3, 4, 5}
# set2 = {4, 5, 6, 7, 8}
# reslut=set1.union(set2)
# print(reslut)

"""Task 3: Set Difference
Write Python code to find and print the elements present in set1 but not in
set2 :
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
# Your code here
# # Output should be: {1, 2, 3}"""

# set1 = {1, 2, 3, 4, 5}
# set2 = {4, 5, 6, 7, 8}
# reslut=set1.difference(set2)
# print(reslut)

"""Task 4: Set Symmetric Difference
Write Python code to find and print the symmetric difference of the following
two sets:
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
# Your code here
# Output should be: {1, 2, 3, 6, 7, 8}"""

# set1 = {1, 2, 3, 4, 5}
# set2 = {4, 5, 6, 7, 8}
# reslut=set1.symmetric_difference(set2)
# print(reslut)

"""task 5: Set Membership Test
Write Python code to check if the element 3 is present in the set my_set :
my_set = {1, 2, 3, 4, 5}
# Your code here
# Output should be: True"""
# data={"name_sarvani",
#        "age_24",
#      "favorite colour_red"}
# print("name_sarvani" in data)


"""Exercise 1: Set Intersection
Write a Python script that finds and prints the intersection of two sets."""

# set1 = {1, 2, 3, 4, 5}
# set2 = {4, 5, 6, 7, 8}
# reslut=set1.intersection(set2)
# print(reslut)

"""Exercise 2: Set Union
Write a Python script that finds and prints the union of two sets."""


# set1 = {1, 2, 3, 4, 5}
# set2 = {4, 5, 6, 7, 8}
# reslut=set1.union(set2)
# print(reslut)

"""Exercise 3: Set Difference
Write a Python script that finds and prints the difference between two sets.
"""


# set1 = {1, 2, 3, 4, 5}
# set2 = {4, 5, 6, 7, 8}
# reslut=set1.difference(set2)
# print(reslut)

"""Exercise 4: Set Symmetric Difference
Write a Python script that finds and prints the symmetric difference between two sets"""

# set1 = {1, 2, 3, 4, 5}
# set2 = {4, 5, 6, 7, 8}
# reslut=set1.symmetric_difference(set2)
# print(reslut)


"""Coding Exercise:
1. Create a Tuple: Write a program that creates a tuple containing three
elements: your name, your age, and your favorite color. Then print the
Quiz Questions: 2
tuple"""

# data=("name_sarvani",
#       "age_24",
#       "favorite colour_red")
# print(data)

"""2. Access Tuple Elements: Write a program that creates a tuple containing the
days of the week. Then, print the third element of the tuple.
"""

# data=("sunday","moday","tuesday","wednesday","thursday","friday","saturday")
# print(data[2])

"""Tuple Concatenation: Write a program that creates two tuples, one
containing odd numbers from 1 to 5 and another containing even numbers
from 2 to 6. Concatenate these two tuples and print the result.
# """
# odd=(1,3,5)
# even=(2,4,6)
# concate=odd+even
# print(concate)

"""4. Tuple Unpacking: Write a program that defines a tuple containing the
dimensions of a rectangle (length and width). Then, unpack this tuple into
two variables and calculate the area of the rectangle."""
# data=("length","width")
# length=80
# width=40
# area_of_rectanle=length*width
# print(area_of_rectanle)

"""5. Check if an Element Exists: Write a program that checks if a given element
exists in a tuple."""

# data=("name_sarvani",
#       "age_24",
#       "favorite colour_red")
# print("name_sarvani" in data)

"""6. Write a Python program to generate a bill for a supermarket purchase. The
program should store the items and their prices in a list of tuples. It should
then iterate over this list to print out each item along with its price. Finally,
calculate and print the total cost of all the items
Sample Input:
items = [("Apple", 99), ("Banana", 99), ("Milk", 49)]
Sample Output:
Item Price
--------------------
Apple 99.00
Banana 99.00
Milk 49.00
--------------------
Total 247.00"""

# items=[("apple",99),("banana",99),("milk",49)]
# total=0
# print(f"item             price")
# print("-"*20)
# for i,j in items:
#     print(f"{i}         {j}.00")
#     total+=j
# print("-"*20)    
# print(f"total      {total}.00")    