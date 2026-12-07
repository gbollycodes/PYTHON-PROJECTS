def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b


def exponentiate(a, b):
    return a ** b


while True:
    print("\nMenu:")
    print("1. Add")
    print("2. Subtract")
    print("3. Divide")
    print("4. Exponentiation")
    print("5. Exit")

    choice = input("Choose an option (1-5): ")

    if choice == "5":
        print("Goodbye!")
        break

    if choice not in ["1", "2", "3", "4"]:
        print("Invalid choice. Please enter a number from 1 to 5.")
        continue

    num1_input = input("Enter first number: ")
    num2_input = input("Enter second number: ")

    if num1_input.replace("-", "", 1).replace(".", "", 1).isdigit() and num2_input.replace("-", "", 1).replace(".", "", 1).isdigit():
        num1 = float(num1_input)
        num2 = float(num2_input)
    else:
        print("Invalid input. Please enter valid numbers.")
        continue

    if choice == "1":
        result = add(num1, num2)
        print(f"Result: {result}")
    elif choice == "2":
        result = subtract(num1, num2)
        print(f"Result: {result}")
    elif choice == "3":
        result = divide(num1, num2)
        print(f"Result: {result}")
    elif choice == "4":
        result = exponentiate(num1, num2)
        print(f"Result: {result}")
