
# Function to read a valid number
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


# Addition function
def add(a, b):
    return a + b


# Subtraction function
def subtract(a, b):
    return a - b


# Multiplication function
def multiply(a, b):
    return a * b


# Division function
def divide(a, b):
    if b == 0:
        return "Cannot divide by zero."
    return a / b
CONVERSION_FACTORS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462
}

def km_to_miles(km):
    return km * CONVERSION_FACTORS["km_to_miles"]

def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32

def kg_to_pounds(kg):
    return kg * CONVERSION_FACTORS["kg_to_pounds"]



def main():
    print("Welcome to Interactive Calculator")

    while True:
        print("\n----- MAIN MENU -----")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Unit Conversions")
        print("6. Quit")

        choice = input("Enter your choice: ")

        if choice in ["1", "2", "3", "4"]:
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")

            if choice == "1":
                print("Addition:", add(a, b))
            elif choice == "2":
                print("Subtraction:", subtract(a, b))
            elif choice == "3":
                print("Multiplication:", multiply(a, b))
            elif choice == "4":
                print("Division:", divide(a, b))

        elif choice == "5":
            print("\n----- UNIT CONVERSIONS -----")
            print("1. KM to Miles")
            print("2. Celsius to Fahrenheit")
            print("3. KG to Pounds")

            conversion = input("Enter conversion choice: ")

            if conversion == "1":
                km = read_number("Enter kilometers: ")
                print("Miles:", km_to_miles(km))
            elif conversion == "2":
                c = read_number("Enter Celsius: ")
                print("Fahrenheit:", celsius_to_fahrenheit(c))
            elif conversion == "3":
                kg = read_number("Enter kilograms: ")
                print("Pounds:", kg_to_pounds(kg))
            else:
                print("Invalid conversion choice.")

        elif choice == "6":
            print("Thank you for using the calculator!")
            break

        else:
            print("Invalid choice. Please select 1 to 6.")


if __name__ == "__main__":
    main()
