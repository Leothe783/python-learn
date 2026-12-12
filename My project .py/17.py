try:
    age = int(input("Enter your age: "))

    if age < 0 or age > 120:
        print("Error: Please enter a valid age between 0 and 120.")
    else:
        print("Age entered is valid:", age)
        if age % 2 == 0:
            print("Your age is an Even number.")
        else:
            print("Your age is an Odd number.")

except ValueError:
    print("Error: Invalid input! Please enter a whole number for age.")