w="programming"
t=tuple(w)
print(t)

for j in t:
    if j not in ['a', 'e', 'i', 'o', 'u','A','E','I','O','U']:
        print(j)
