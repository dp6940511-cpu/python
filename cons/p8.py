import math
n=5436
s=0

while n>0:
    r=math.floor(n%10)
    s=s*10+r
    n=math.floor(n/10)

print("Reverse number :",s)