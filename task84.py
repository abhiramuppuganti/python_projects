s=25
while True:
    g=int(input("guess the number:"))
    if g==s:
        print("Correct Number")
        break
    elif g<s:
        print("Too Low")
    else:
        print("Too High")
   