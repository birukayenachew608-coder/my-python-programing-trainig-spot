x = float(input("Enter your mark: "))
if x <= 0 and x >= 100:
    print("Invalid mark!")
else:
    if x > 90:
        print("A+")
    else:
        if x > 80:
            print("A")
        else:
            if x > 65:
                print("B")
            else:
                if x > 50:
                    print("C")
                else:
                    print("Fail")

