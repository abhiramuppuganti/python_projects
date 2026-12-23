ch=input("enter a alphabet:")
if  len(ch)==1 and ch.isalpha():
    if ch.lower() in "aeiou":
       print(" vowel:",ch)
    else:
       print(" consontant:",ch)

  