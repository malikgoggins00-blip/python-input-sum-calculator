# python-input-sum-calculator
A simple Python program that accepts user input, adds two numbers, and uses exception handling to validate numeric input.

try:
    name = input("enter a name:")
    first = int(input("enter a number for 'x':"))
    second = int(input("enter a number for 'y':"))
    print("the sum is", first + second)

except ValueError:
    print("Error: Invalid input! Please enter numeric values only")
except:
    print("An error occurred")
