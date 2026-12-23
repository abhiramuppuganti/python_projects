n=int(input("enter a number:"))
c=0
n=abs(n)
while n>0:
    c+=1
    n=n//10
print("number of digites:",c)    