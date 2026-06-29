# 1: Division of two numbers with exception handling

try:
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
    result = num1 / num2
    print(f"Result: {num1} / {num2} = {result}")
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
except ValueError:
    print("Error: Invalid input. Please enter numeric values only.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")