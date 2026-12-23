for n in range(1,1001):
  sum=0
  temp=n
  while temp>0:
    r=temp%10
    sum=sum*10+r
    temp=temp//10
  if sum==n:
    print(n)
