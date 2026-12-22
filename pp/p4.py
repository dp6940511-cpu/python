import pandas as pd

a={"name":['dev','div','divy'],"s1":[22,33,44],"s2":[44,55,66],"s3":[55,66,77]}
df=pd.DataFrame(a) 

df["total"]=df["s1"]+df["s2"]+df["s3"]
df["avg"]=df["total"]/3
print(df)
