n=int(input("enter a number:"))
if n<=1:
    print("not prime number")
else:
    for x in range(2,n):
        if n%x==0:
            print("not  prime number ")
            break
    else:
        print("prime number")