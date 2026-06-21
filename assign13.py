"""Assignment 13: Compound Interest Calculator

Write a Python program that:

Accepts principal, rate, and time.
Calculates compound interest.

Input:
Principal = 1000
Rate = 10
Time = 2

Output:
Amount = 1210.0
Compound Interest = 210.0"""

p =float(input("Enter principal: "))
r =float(input("Enter rate: "))
t =float(input("Enter time: "))

amount=p*(1+(r/100))**t

ci=amount-p
print("Amount= ",amount)
print("Compunt Interest= ",ci)





