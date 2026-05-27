a = int(input("enter a number : "))
b = int(input("enter a number : "))
c = int(input("enter a number : "))

if a != 0 and b != 0 and c != 0:
    print("All the numbers have boolean value as True")
else:
    print("At least one number has boolean value as False")

a = 10
b = -10
c = 0

if a > 0 or b > 0:
    print("Either of the numbers is greater than 0")
else:
    print("No number is greater than 0")

if b > 0 or c > 0:
    print("Either of the numbers is greater than 0")
else:
    print("No number is greater than 0")
