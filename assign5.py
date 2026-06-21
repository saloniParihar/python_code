"""Assignment 5: Average Marks Calculator

Write a Python program that:

Accepts marks of 3 subjects.
Calculates average.

Input:
Marks = 80, 90, 70

Output:
Average = 80.0"""

m1 = int(input("Enter the marks of subject1: "))
m2 = int(input("Enter the marks of subject2: "))
m3 = int(input("Enter the marks of subject3: "))

average = (m1+m2+m3)/3
print("Average =",average)

