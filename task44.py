a=int(input("enter a fisrt number:"))
b=int(input("enter a second number:"))
c=int(input("enter a third number:"))
if a<=b and a<=c:
    print("it the smallest number:",a)
elif b<=a and b<=c:
    print("it the smallest number:",b)
else:
    print("it is smallest number:",c)
