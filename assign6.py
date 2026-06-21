"""Assignment 6: Discount Calculator

Write a Python program that:

Accepts total amount.
Calculates 10% discount and final price.

Input:
Amount = 1000

Output:
Discount = 100
Final = 900
----------------------------------------------------------------"""
total_amount= int(input("Enter the total amount: "))
discount = (total_amount*10)/100

final= total_amount-discount
print("Discount = ",discount)
print("final = ",final)