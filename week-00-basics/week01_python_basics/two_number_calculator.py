a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
print(f"Sum: {a + b}")
print(f"Difference: {a - b}")
print(f"Product: {a * b}")
if b != 0:
    print(f"Division: {a / b}")
else:
    print("Cannot divide by zero")