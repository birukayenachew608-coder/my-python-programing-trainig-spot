x=float(input("Enter the first number:"))
y=float(input("Enter the second number:"))
try:
    result=x/y
    print(result)
except ZeroDivisionError:
    print("can not divide by zero")

#print("program continues")