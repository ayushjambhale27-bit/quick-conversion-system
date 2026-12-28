def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def km_to_miles(km):
    return km * 0.621371


def kg_to_pounds(kg):
    return kg * 2.20462


def main():
    while True:
        print("\n===== UNIT CONVERTER =====")
        print("1. Celsius to Fahrenheit")
        print("2. Kilometers to Miles")
        print("3. Kilograms to Pounds")
        print("4. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "4":
            print("Thank you for using Unit Converter!")
            break

        if choice not in ("1", "2", "3"):
            print("Invalid choice! Please select 1, 2, 3 or 4.")
            continue

        value = input("Enter the value to convert: ").strip()
        if not value:
            print("Error: Input cannot be blank.")
            continue

        try:
            number = float(value)
        except ValueError:
            print("Error: Please enter a valid number.")
            continue

        if choice == "1":
            print(f"Converted value: {celsius_to_fahrenheit(number):.2f} F")
        elif choice == "2":
            print(f"Converted value: {km_to_miles(number):.2f} miles")
        elif choice == "3":
            print(f"Converted value: {kg_to_pounds(number):.2f} pounds")


if __name__ == "__main__":
    main()
