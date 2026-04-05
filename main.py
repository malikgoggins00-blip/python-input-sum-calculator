try:
    name = input("enter a name:")
    first = int(input("enter a number for 'x':"))
    second = int(input("enter a number for 'y':"))
    print(name, "the sum is", first + second)

except ValueError:
    print("Error: Invalid input! Please enter numeric values only")
except:
    print("An error occurred")
