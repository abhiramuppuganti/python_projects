n=int(input("enter a number:"))
sum=0
for x in range(1,n):
    if n%x==0:
        sum+=x
        if sum==n:
            print("it is perfect number",sum)
        else:
            print("it is not perfect number",sum)
        