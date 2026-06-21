"""----------------------------------------------------------------------
Assignment 9: Fuel Cost Calculator

Write a Python program that:

Accepts distance (km), mileage (km/litre), and petrol price.
Calculates total fuel cost.

Input:
Distance = 100
Mileage = 20
Petrol Price = 100

Output:
Cost = 500"""

distance = int(input("Enter the distance in km: "))
mileage = int(input("Enter mileage km/litre: "))

petrol_price = int(input("Enter petrol price per litre: "))

fuel_used= distance/mileage

cost = fuel_used * petrol_price
print("Cost =",cost)


