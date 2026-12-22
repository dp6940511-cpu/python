t=(1,3,5,7,3,5,7,8,9,2,3,5,7,5)
l=list(t)
print(l)
n=len(l)
a=0
b=0
for i in range(n):
    a=0
    b=0
    for j in range(i+1,n):
        if i==j:
            a+=1
        if a>0:
            print(i)
'''print(a)
print(b)'''
            
