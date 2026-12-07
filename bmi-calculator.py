while True:
    print("BMI Calculator")
    print("Enter height in meters and weight in kilograms.")
    print("Type 'quit' at any time to exit.")

    height_input = input("Height (m): ").strip().lower()
    if height_input == "quit":
        break

    weight_input = input("Weight (kg): ").strip().lower()
    if weight_input == "quit":
        break

    try:
        height = float(height_input)
        weight = float(weight_input)
    except ValueError:
        print("Please enter valid numeric values.")
        continue

    if height <= 0 or weight <= 0:
        print("Height and weight must be positive values.")
        continue

    bmi = weight / (height ** 2)
    print(f"Your BMI is: {bmi:.2f}")

    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    print(f"Category: {category}")

print("Thank you for using the BMI Calculator!")
