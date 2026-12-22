t=(5,9,6,3,2,1,4,7,8)

max=t[0]

for i in t:
    if max<i:
        max=i

min=t[0]

for i in t:
    if min>i:
        min=i

print("min =",min)
print("max =",max)
sum=min+max
print(sum)
