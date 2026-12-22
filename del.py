a=[45,89,67,87,54,90]
i=0
n=55
p=2
while i<=len(a)+1:
    if i==p:
        a[i]=a[i-1]
    i=i+1
    
a[p-1]=n
print(a)
    
