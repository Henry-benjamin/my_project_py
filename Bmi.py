#Body Mass Index
weight = float(input("Enter your weight in kilograms: "))
height = float(input("Enter your height in metres: "))
bmi = weight / (height * height)
print(f"Your BMI is  {bmi:.1f}")