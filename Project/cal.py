import math


def cal_factorial():
    try:
        n = int(input("Enter a number to calculate factorial: "))
        if n < 0:
            print("Factorial is not defined for negative numbers.")
        elif n == 0 or n == 1:
            print("Factorial: 1")
        else:
            print(f"Factorial: {math.factorial(n)}")
    except ValueError:
        print("Please enter a valid integer.")

def compound_interest():
    try:
        principal = float(input("Enter the principal amount: "))
        rate = float(input("Enter the annual interest rate (in %): ")) / 100
        time = float(input("Enter the time in years: "))
        n = int(input("Enter the number of times interest is compounded per year: "))
        
        amount = principal * (1 + (rate / n))**(n * time)
        ci = amount - principal
        print(f"Compound Interest: {ci:.2f}")
    except ValueError:
        print("Invalid input. Please enter numbers.")

def area_of_circle():
    try:
        radius = float(input("Enter the radius of the circle: "))
        if radius < 0:
            print("Radius cannot be negative.")
        else:
            area = math.pi * (radius ** 2)
            print(f"Area of Circle: {area:.2f}")
    except ValueError:
        print("Invalid input. Please enter a number.")
