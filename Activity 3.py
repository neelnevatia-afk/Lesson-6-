height=float(input("Enter your height in Centimeters: "))
weight=float(input("Enter your weight in Kilograms: "))
bmi=weight/(height/100)**2
if bmi<18.5:
    print("You are Underweight")
elif bmi>=18.5 and bmi<25:
    print("You are Normal")
elif bmi>=25 and bmi<30:
    print("You are Overweight")
else:
    print("You are Obese")