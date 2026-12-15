f=int(input("enter a number:"))
fact=1
for x in range(1,f+1):
    if f==0:
        print(fact)
    else:
        fact*=x
print(fact)