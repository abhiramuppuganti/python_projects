y=int(input("enter a year:"))
if y%400==0:
    print("it is a leap year:",y)
elif y%4==0:
     print("it is a leap year:",y)
elif y%100==0:
      print("it is not a leap year:",y)
else:
     print("no leap year")