s={2,6,5,3,8}
l=list(s)
max=l[0]
for i in l:
    if max<i:
        max=i
s=set(l)
print(max)

