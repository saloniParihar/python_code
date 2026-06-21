"""Assignment 10: Percentage Calculator

Write a Python program that:

Accepts total marks and obtained marks.
Calculates percentage.

Input:
Total = 500
Obtained = 400

Output:
Percentage = 80%"""

total_mark = int(input("Enter the total mark: "))
obtained = int(input("Enter the obtained mark: "))

percentage = (obtained/total_mark)*100

print("percentage =",percentage,"%")
