
# =========================================
# Exception handling
# =========================================

"""
Exception handling in Python allows you to handle
errors gracefully and take corrective actions without
stopping the execution of the program.
"""

# Exception try, except block

try:
    a = b
except:
    print("The variable has not been assigned. ")

try:
    a = b
except NameError as ex:
    print(ex)

try:
    division = 1 / 0
except ZeroDivisionError as zde:
    print(zde)
    print("please enter the denominator greater than zero!")

# Multiple except blocks

try:
    a = b
    result = 1 / 0

except ZeroDivisionError as ex:
    print(ex)

except Exception as ex1:
    print(ex1)

# User input and exception handling

try:
    num1 = int(input("Enter a first number: "))
    num2 = int(input("Enter the second number: "))
    result = num1 / num2

except ValueError:
    print("This is not a valid number!")

except ZeroDivisionError:
    print("Please enter the denominator greater than zero!")

except Exception as ex:
    print(ex)

# Try, except, else block

try:
    num1 = int(input("Enter a first number: "))
    num2 = int(input("Enter the second number: "))
    result = num1 / num2

except ValueError:
    print("This is not a valid number!")

except ZeroDivisionError:
    print("Please enter the denominator greater than zero!")

except Exception as ex:
    print(ex)

else:
    print(f"Your division result is {result}")

# Try, except, else and finally

try:
    num1 = int(input("Enter a first number: "))
    num2 = int(input("Enter the second number: "))
    result = num1 / num2

except ValueError:
    print("This is not a valid number!")

except ZeroDivisionError:
    print("Please enter the denominator greater than zero!")

except Exception as ex:
    print(ex)

else:
    print(f"Your division result is {result}")

finally:
    print("Execution complete")

# File handling and exception handling

try:
    with open("example.txt", "r", encoding="utf-8") as file:
        content = file.read()
        print(content)

except FileNotFoundError:
    print("The file does not exist")

except Exception as ex:
    print(ex)

finally:
    print("Execution complete")

# Raising exceptions

try:
    age = int(input("Enter your age: "))

    if age < 0:
        raise ValueError("Age cannot be negative!")

    print(f"Your age is {age}")

except ValueError as ex:
    print(ex)

# Custom exceptions

class NegativeNumberError(Exception):
    pass

try:
    num = int(input("Enter a number: "))

    if num < 0:
        raise NegativeNumberError("Negative number is not allowed!")

    print(num)

except NegativeNumberError as ex:
    print(ex)
