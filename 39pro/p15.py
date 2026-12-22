d = {"A": 50,"B": 20,"C": 40,"D": 10}

s= dict(sorted(d.items(), key=lambda item: item[1]))

print(s)