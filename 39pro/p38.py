import pandas as pd

s=[1,2,1,9,3,4,5,6,7,8,9,10]
df=pd.DataFrame(s)
print("Mean : ",df.mean())
print("Median : ",df.median())
print("Mode : ",df.mode())