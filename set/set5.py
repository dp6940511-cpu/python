l=[34,56,71,12,97,57]
ll=[]

for i in l:
    if i%2==0:
        ll.append(i)

s=set(ll)
print(s)
