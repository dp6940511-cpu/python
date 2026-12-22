t=(9,8,7,6,5,4,3,2,1)
l=list(t)
for i in range(len(l)):
    for j in range(i+1,len(l)):
        if l[i]>l[j]:
            temp=l[i]
            l[i]=l[j]
            l[j]=temp
            
print("ascening : ")
print(l)

t=tuple(l)
n=len(t)

for i in range(n-1):
    if i==n-2:
        print(t[i])
