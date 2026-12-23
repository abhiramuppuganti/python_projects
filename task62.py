n=int(input("enter a number:"))
sum=0
temp=n
digits=len(str(n))
while temp>0:
   digit=temp%10
   sum=sum+digit**digits
   temp=temp//10
if sum==n:
    print("armstrong number")
else:
    print("not armstrong number")