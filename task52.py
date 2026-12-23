a=int(input("enter amount:"))
b=1000
if a<=0:
    print("invalid withdrawal amount")
elif a>b:
    print("insufficient balance:")
else:
    b=b-a
    print("withdraw successful")
    print("remaining balance:",b)