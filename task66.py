a=int(input("enter a fisrt number:"))
b=int(input("enter a second number:"))
c=int(input("enter a third number:"))
if a>=b and a<=c or a<=b and a>=c:
    print("it the largest number:",a)
elif b>=a and b<=c or b<=a and b>=c:
    print("it the largest number:",b)
else:
    print("it is largest number:",c)
