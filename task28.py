unit=int(input("Enter electricity units:"))
if unit <= 100:
    bill=unit*2
elif unit <=200:
    bill=(100*2)+(unit-1000)*3
else:
    bill=(100*2)+(100*3)+(unit-200)*5
    
print("current bill:",bill)