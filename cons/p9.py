import math
n=371
n1=n
s=0

while n>0:
    r=math.floor(n%10)
    s=s+(r*r*r)
    n=math.floor(n/10)

if n1==s:
    print("this number is armstrong number")
else:
    print("This number is not armstrong number")