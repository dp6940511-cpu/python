import math
n=76543
s=0

while n>0:
    r=math.floor(n%10)
    s=s+r
    n=math.floor(n/10)

print("Sum of digits :",s)