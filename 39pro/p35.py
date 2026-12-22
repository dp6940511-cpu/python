import pandas as pd

s={'Name':['hetvi','diya','raju','ved','disha'],'Marks':[50,90,88,70,98]}
df=pd.DataFrame(s)
print(df[df['Marks']>80])