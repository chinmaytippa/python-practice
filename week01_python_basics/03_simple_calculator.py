num1=float(input("Enter the first number:"))
num2=float(input("Enter the second number:"))
operator=input("Enter the requried operator among(+,-,*,/):")
if operator=="+":
    print("result=",num1+num2)
elif operator=="-":
    print("result",num1-num2)
elif operator=="*":
    print("result",num1*num2)
elif operator=="/":
    if num2!=0:
        print("result",num1/num2)
    else:
        print("can not divided by zero")
else:
    print("invalid operator")
