n=int(input("enter a number:"))
n=abs(n)
p=1
while n>0:
    d=n%10
    p=p*d
    n=n//10
print("product of digit",p)