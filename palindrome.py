n=int(input("enter a palindrom number:"))
sum=0
temp=n
while n>0:
    r=n%10
    sum=sum*10+r
    n=n//10
if temp==sum:
   print("it is palindrom",sum)
else:
   print("it is not palindrom",sum)
           
