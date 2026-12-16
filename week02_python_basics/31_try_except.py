# Write a program that accepts two numbers and divides the first number by the second.
# - Use try and except.
# - Handle invalid number input.
# - Handle division by zero.

try:
    a=int(input("Enter Your First Number: "))
    b=int(input("Enter Your Second Number: "))
    result=a/b
    print("Result",result)
except ValueError:
    print("\n Invalid input,Enter the valid Number")
except ZeroDivisionError:
    print("\ncan't divided by zero")