# try:
#     num=int(input("Enter the integer number : "))
#     print("your number is :",num)
# except ValueError:
#     print("invalid input ! Enter the number .")
    
try:
    num=int(input("Enter the first number :"))
    num2=int(input("Enter the second number :"))
    result=num/num2
    print(result)
except ZeroDivisionError:
    print ("please enter valid number")


