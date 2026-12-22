l={"A":50,"B":80,"C":70,"D":90,"E":60}

m=0
k="" 
for key in l:
    if l[key] > m:
        m=l[key]
        k=key

print("Key with max value : ",k)
print("Max value : ",m)