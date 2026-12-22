l = [89,78,45,25,58,65,94,38]

new = 90
p = 4
l=l+[0]
for i in range(len(l)-1,p-1,-1):
    l[i] = l[i-1]
l[p-1] = new

print(l)
