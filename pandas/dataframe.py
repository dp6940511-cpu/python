import pandas as pd
import numpy as np


# dict={'id':[1,2,3,4,5,6,7],'Name':['raj','riva','riya','ravi','riyan','raxit','rajvi'],'City':['surat','vapi','ahmedabad','surendranagar','vadodara','anand','navsari'],'Maths':[50,33,55,88,77,99,59],'Science':[50,33,55,88,77,99,59]}
# df=pd.DataFrame(dict, index=['a','b','c','d','e','f','g'])
# df['Marks']=df['Maths']+df['Science']
# df['Gender']=pd.Series(['male','female','female','male','male','male','female'],index=['a','b','c','d','e','f','g'])
# print(df.loc[:,'Name']) 


dict={'Name':['Alice',None,'Charlie','David','Eisha','Fena','Griva','Heli'],'Age':[25,30,22,28,22,24,20,27],'City':['New york','London','Paris','Tokyo','New york','London','Paris','Tokyo']}
df=pd.DataFrame(dict)
# print(df.head(3))
# print(df.tail(2))
# print(df.shape)
# print(df.columns)
# print(df.dtypes)
# print(df.describe())
# print(df.info())
# print(df.T)
# print(df['Name'])
# print(df[1:3])
# print(df.loc[2])
# print(df.iloc[2])
# print(df[['Name','Age']])
# print(df[df['Age']>25])
# print(df[df['City']=='London'])
# print(df[(df['Age']>20) & (df['City']=='London')])
# print(df[(df['Age']<22) | (df['City']=='London')])
df['Salary']=[50000,60000,45000,52000,50000,60000,45000,52000]
df['Age']=df['Age']+1
# df.drop('Salary', axis=1, inplace=True)
# df.drop(1,inplace=True)
# df.rename(columns={'Name':'Full Name'},inplace=True)
# print(df.isnull())
# print(df.isnull().sum())
# print(df.dropna())
print(df.fillna(0))
# df.ffill(inplace=True)
# df = df.bfill()
# df=df.groupby('City')
# print(df.groupby("City")["Age"].mean())
# print(df.groupby("City").size())
# print(df.groupby("City").agg({'Age':['mean','max','min']}))
# print(df)
# df = pd.read_csv("demo.csv")
print(df)