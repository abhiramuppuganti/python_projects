n=int(input("enter a number:"))
n=abs(n)
l=n%10
while n>=10:
    n=n//10
first=n
print("first",first)
print("last",l)