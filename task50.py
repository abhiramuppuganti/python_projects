ch=input("enter a name:")
if len(ch)!=1:
    print("you only one character")
elif ch.isupper():
    print("upper case")
elif ch.islower():
    print("lower case")
elif ch.isdigit():
    print("digites")
else:
    print("spacial character")