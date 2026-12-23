n=input("enter a number:")
for i in range(10):
    c=0
    for digit in n:
        if digit==str(i):
            c+=1
    if c>0:
        print(i,"occurs",c,"times" )
