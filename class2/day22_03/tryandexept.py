x=int(input("Enter the first no :"))
y=int(input("Enter the second no :"))
try:
    result=x/y
    print("the divation of two no",result)
except ZeroDivisionError:
    print(" the second number is zero so can't divide the numbers !")
