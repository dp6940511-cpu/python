import pandas as pd

s=[1,2,3,4,None,5,6,7,8,9,None]
df=pd.DataFrame(s)
print(df.fillna(0))