import math
n=int(input("Enter value of n : "))
t=n
sum=0

for i in range(n):
    r=math.floor(n%10)
    sum=sum*10+r
    n=math.floor(n/10)


if t==sum:
    print("Pelidron")
else:
    print("Not pelidron")
