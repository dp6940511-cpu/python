import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# x=[1,2,3,4,5]
# y=[10,15,8,20,18]
# sns.lineplot(x=x,y=y)
# plt.title('simple line plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()

# tips=sns.load_dataset('tips')
# sns.lineplot(data=tips, y='size', x='total_bill', marker='*', dashes=True)
# plt.title('Average total bill by day')
# plt.xlabel('day')
# plt.ylabel('total bill ($)')
# plt.legend()
# plt.grid(True)
# plt.show() 

# tips=sns.load_dataset('tips')
# sns.lineplot(data=tips, y='size', x='total_bill', marker='*')
# plt.title('Average total bill by day')
# plt.xlabel('day')
# plt.ylabel('total bill ($)')
# plt.show()

# tips=sns.load_dataset('tips')
# sns.lineplot(data=tips, y='size', x='total_bill', hue='sex', marker='o')
# plt.title('Average total bill by day')
# plt.xlabel('day')
# plt.ylabel('total bill ($)')
# plt.show() 

# tips=sns.load_dataset('tips')
# sns.lineplot(data=tips, y='day', x='total_bill', marker='o',estimator='mean',ci=95)
# plt.title('Average total bill by day')
# plt.xlabel('day')
# plt.ylabel('total bill ($)')
# plt.show()


# tips = sns.load_dataset("tips")
# sns.lineplot(data=tips,x="day",y="total_bill",estimator="mean",ci=95,marker="o")
# plt.xlabel("Day")
# plt.ylabel("Total Bill ($)")
# plt.show()

tips = sns.load_dataset("tips")
sns.lineplot(data=tips,x="day",y="total_bill", hue='sex', style='smoker', markers=True, dashes=True, lw=2,errorbar=None)
plt.xlabel("Day")
plt.ylabel("Total Bill ($)")
plt.show()