i=int(input("enter your income:"))
if i<=250000:
    tax=0
elif i>=500000:
    tax=i*5/100
elif i>=1000000:
     tax=i*10/100
elif i>=2000000:
     tax=i*20/100
else:
     tax=i*30/100
print("income tax",tax)     


