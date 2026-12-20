
# Interactive Calculator and Unit Converter

# Conversion factors
CONVERSIONS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462
}


# Function to read a valid number
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a number.")


# Arithmetic functions
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero."
    return a / b


# Unit conversion functions
def km_to_miles(km):
    return km * CONVERSIONS["km_to_miles"]


def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def kg_to_pounds(kg):
    return kg * CONVERSIONS["kg_to_pounds"]


# Main program
def main():
    while True:
        print("\n===== INTERACTIVE CALCULATOR =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Unit Converter")
        print("6. Quit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "6":
            print("Thank you for using the calculator!")
            break

        elif choice in ("1", "2", "3", "4"):
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")

            if choice == "1":
                result = add(a, b)
            elif choice == "2":
                result = subtract(a, b)
            elif choice == "3":
                result = multiply(a, b)
            else:
                result = divide(a, b)

            print("Result:", result)

        elif choice == "5":
            while True:
                print("\n===== UNIT CONVERTER =====")
                print("1. Kilometres to Miles")
                print("2. Celsius to Fahrenheit")
                print("3. Kilograms to Pounds")
                print("4. Back to Main Menu")

                unit_choice = input("Choose conversion (1-4): ").strip()

                if unit_choice == "4":
                    break

                elif unit_choice == "1":
                    km = read_number("Enter kilometres: ")
                    print("Miles:", round(km_to_miles(km), 2))

                elif unit_choice == "2":
                    c = read_number("Enter Celsius: ")
                    print("Fahrenheit:",
                          round(celsius_to_fahrenheit(c), 2))

                elif unit_choice == "3":
                    kg = read_number("Enter kilograms: ")
                    print("Pounds:", round(kg_to_pounds(kg), 2))

                else:
                    print("Invalid choice! Select 1 to 4.")

        else:
            print("Invalid choice! Please select 1 to 6.")


# Run the program
if __name__ == "__main__":
    main()





