
h,w = input("Enter your High and Weight : ").split(" ")
h = float(h)
w = int(w)
bmi = w/h**2
if (bmi >= 30):
    print("Fat")
elif (bmi < 30 and bmi >= 25):
    print("Getting Fat")
elif (bmi < 25 and bmi >= 23):
    print("More than Normal Weight")
elif (bmi < 23 and bmi >= 18.50):
    print("Normal Weight")
else:
    print("Less Weight")