"""Assignment 12: Change Return System

Write a Python program that:

Accepts amount.
Calculates ₹100, ₹50, ₹10 notes.

Input:
Amount = 380

Output:
₹100 x 3
₹50 x 1
₹10 x 3"""

note100 = amount//100
amount = amount % 100

note50 = amount//50
amount = amount %50

note10 = amount//10

print("₹100x",note100)
print("₹50x",note50)
print("₹10x",note10)








