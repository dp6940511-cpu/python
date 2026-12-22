t=(8,4,2,6,8,3,5,7,8,9,1)
'''c=0
for i in t:
    if i==8:
        c+=1

print(c)'''
l=list(t)

t=tuple(l)
l=l.count(8)
print(l)
print(t)
