# Project 1: Travel Recommendation Program
miles = float(input("How far would you like to travel in miles? "))

if miles < 3:
    print("I suggest Bicycle to your destination.")
elif miles < 300:
    print("I suggest Motorcycle to your destination.")
else:
    print("I suggest Super Car to your destination.")