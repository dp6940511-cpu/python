l=[34,78,56,43,90,23,5]

for i in range(len(l)):
    for j in range(i+1,len(l)):
        if l[i]>l[j]:
            temp=l[i]
            l[i]=l[j]
            l[j]=temp
            
print("ascening : ")
print(l)
        
n=len(l)

for i in range(n-1):
    if i==n-2:
        print(l[i])
