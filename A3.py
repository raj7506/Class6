#weight/(height/100)**2
weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in cm: "))
answer = weight/(height/100)**2
print("Your BMI is", answer)
if answer<=18.4:
    print("You are under weight")
elif answer<=24.9:
    print("You are healthy")
elif answer<=29.9:
    print("You are overweighted")
elif answer<=34.9:
    print("You are severly overweighted")
elif answer<=39.9:
    print("You are obese")
else:
    print("You are severly overobese")