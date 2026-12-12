# ==========================================
# Project: Advanced Menu-Driven Calculator
# Language: Python
# Concepts:
# Functions, Data Types, Operators,
# If-Elif-Else, While Loop, Break,
# Exception Handling
# ==========================================


# 1. Addition
def add_numbers(a, b):
    return a + b


# 2. Subtraction
def subtract_numbers(a, b):
    return a - b


# 3. Multiplication
def multiply_numbers(a, b):
    return a * b


# 4. Division
def divide_numbers(a, b):
    if b == 0:
        return "Cannot divide by zero!"
    return a / b


# 5. Floor Division
def floor_division(a, b):
    if b == 0:
        return "Cannot divide by zero!"
    return a // b


# 6. Modulus
def modulus(a, b):
    if b == 0:
        return "Cannot divide by zero!"
    return a % b


# 7. Exponentiation
def power(a, b):
    return a ** b


# 8. Average
def average(a, b):
    return (a + b) / 2


# 9. Absolute Value
def absolute_value(a):
    return abs(a)


# Main Program

print("=" * 45)
print("       ADVANCED PYTHON CALCULATOR")
print("=" * 45)


while True:

    print("\n----------- CALCULATOR MENU -----------")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Floor Division (//)")
    print("6. Modulus (%)")
    print("7. Exponentiation (**)")
    print("8. Average")
    print("9. Absolute Value")
    print("10. Exit")
    print("---------------------------------------")

    try:

        choice = int(input("Enter your choice (1-10): "))

        # Exit
        if choice == 10:
            print("\nThank you for using the calculator!")
            break

        # Invalid Choice
        elif choice < 1 or choice > 10:
            print("Invalid choice! Select between 1 and 10.")

        # Absolute Value
        elif choice == 9:

            a = float(input("Enter a number: "))

            result = absolute_value(a)

            print("\nAbsolute Value:", result)

        else:

            # Taking Two Numbers
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            # Performing Operations

            if choice == 1:
                result = add_numbers(a, b)
                operation = "Addition"

            elif choice == 2:
                result = subtract_numbers(a, b)
                operation = "Subtraction"

            elif choice == 3:
                result = multiply_numbers(a, b)
                operation = "Multiplication"

            elif choice == 4:
                result = divide_numbers(a, b)
                operation = "Division"

            elif choice == 5:
                result = floor_division(a, b)
                operation = "Floor Division"

            elif choice == 6:
                result = modulus(a, b)
                operation = "Modulus"

            elif choice == 7:
                result = power(a, b)
                operation = "Exponentiation"

            elif choice == 8:
                result = average(a, b)
                operation = "Average"

            # Display Result

            print("\n----------- RESULT -----------")
            print("Operation:", operation)
            print("First Number:", a)
            print("Second Number:", b)
            print("Result:", result)
            print("------------------------------")

    except ValueError:
        print("Invalid input! Please enter numeric values.")

    except OverflowError:
        print("Number is too large to calculate.")
