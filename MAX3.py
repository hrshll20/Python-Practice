# Input three numbers from the user
a = float(input("Enter first number (a): "))
b = float(input("Enter second number (b): "))
c = float(input("Enter third number (c): "))

# Find the maximum using if-elif-else
if (a >= b) and (a >= c):
    print(f"The maximum number is: {a}")
elif (b >= a) and (b >= c):
    print(f"The maximum number is: {b}")
else:
    print(f"The maximum number is: {c}")
