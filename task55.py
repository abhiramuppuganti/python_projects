a=float(input("enter oder amount:"))
if a<=500:
    d=0
elif a>=1500:
    d=a*5/100
elif a>=2500:
     d=a*10/100
elif a>=3500:
     d=a*15/100
else:
     d=a*20/100
fp=a-d
print(" order amount",a)       
print(" discount",d) 
print("final price:",fp) 