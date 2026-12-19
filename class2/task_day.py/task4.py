x = float(input("Enter your mark: "))

if x > 90 and x <= 100:
    print("A+")
elif x > 80 and x <= 90:
    print("A")
elif x > 65 and x <= 80:
    print("B")
elif x > 50 and x <= 65:
    print("C")
else:
    print("Fail")
