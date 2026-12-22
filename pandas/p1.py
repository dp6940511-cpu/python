import pandas as pd
import numpy as np

##1
# a=np.array([10,20,30,40,50])
# sr=pd.Series(a)
# print(sr)

##2
# a=np.array([100,200,300])
# sr=pd.Series(a,index=['a','b','c'])
# print(sr)

##3
# a=np.array([10,20,30,40,50])
# sr=pd.Series(a)
# print(sr>25)

##4
# a=np.array([1,'None',3,'None',5])
# sr=pd.Series([1,None,3,None,5])
# print(sr.fillna(0))

##5
# a=np.array([10,20,30,40,50])
# sr=pd.Series(a)
# print(sum(sr))
# print(min(sr))
# print(max(sr))
# print(np.mean(sr))

##6
# marks=np.array([95, 88, 92, 76])
# sr=pd.Series(marks, index=['john','david','bob','vinay'])
# print(sr[sr>90])

##10
# a=np.array([1,2,3,4,5,6,7,8,9,10])
# sr=pd.Series(a)
# print(sr[sr%3==0])

##11
# a=pd.Series([1,2,3,4,5])
# b=pd.Series([5,4,3,2,1])
# x=a*b
# print(x)

##12
# x=np.random.randint(0,101,20)
# sr=pd.Series(x)
# r=(x%5==0).sum()
# print(r)

##7
# data={'Name':['Amit', 'Neha', 'Rahul', 'Priya'],'Age':[20, 19, 21, 20],'Marks':[85, 92, 78, 95],'Grade':['B', 'A', 'C', 'A']}
# df=pd.DataFrame(data)
# df = df.drop("Grade", axis=1)
# print(df)

##8
# data={'Name':['Amit', 'Neha', 'Rahul', 'Priya'],'Age':[20, 19, 21, 20],'Marks':[85, 92, 78, 95],'Grade':['B', 'A', 'C', 'A']}
# df=pd.DataFrame(data)
# df = df.sort_values(by="Age", ascending=True)
# print(df)

##9
# data={'Name':['Amit', 'Neha', 'Rahul', 'Priya'],'Age':[20, 19, 21, 20],'Marks':[85, 92, 78, 95],'Grade':['B', 'A', 'C', 'A']}
# df=pd.DataFrame(data)
# avg_marks = df.groupby("Grade")["Marks"].mean()
# print(avg_marks)

##13
# data = {'Name':['Amit', 'Neha', 'Rahul'],'Math':[80, 90, 75],'Science':[85, 95, 70],'English':[78, 88, 82]}
# df = pd.DataFrame(data)
# df['Total']=df['Math']+df['Science']+df['English']
# df['Average']=df['Total']/3
# print(df)