p=input("enter your password:")
if(len(p)>=8 and 
   any (ch.isupper() for ch in p)
and
   any (ch.islower() for ch in p)
and
   any (ch.isdigit() for ch in p)
and
   any (ch.isalnum() for ch in p)):
    print("valid password")  
else:
    print("invalid password")    

