n=int(input("enter a number for fibnacci series:"))
a=0
b=1
sum=0
for x in range(0,n+1):
    print(a)
    sum=a+b
    a=b
    b=sum