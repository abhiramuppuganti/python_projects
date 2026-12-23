a=int(input("enter the number"))
b=int(input("enter the number"))
x=a
y=b
while b!=0:
    a,b=b,a%b
gcd=a
lcm=(x*y)//gcd
print("LCM",lcm)