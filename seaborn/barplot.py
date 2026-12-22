import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# b=[10,22,30,40]
# a=['a','b','c','d']
# sns.barplot(x=a,y=b,color='green')
# plt.show()


# tips = sns.load_dataset("tips")
# sns.barplot(data=tips, x="day", y="total_bill")
# plt.title("Average Total Bill by Day")
# plt.xlabel("Day")
# plt.ylabel("Total Bill ($)")
# plt.show()


# tips = sns.load_dataset("tips")
# sns.barplot(data=tips, x="day", y="total_bill", hue='sex')
# plt.title("Average Total Bill by Day and sex")
# plt.xlabel("Day")
# plt.ylabel("Total Bill ($)")
# plt.show()

# tips = sns.load_dataset("tips")
# sns.barplot(data=tips, y="day", x="total_bill", orient='h', color='black')
# plt.title("Average Total Bill by Day")
# plt.xlabel("Day")
# plt.ylabel("Total Bill ($)")
# plt.show()

# tips = sns.load_dataset("tips")
# sns.barplot(data=tips, x="day", y="total_bill", estimator='sum', ci=None)
# plt.title("Average Total Bill by Day")
# plt.xlabel("Day")
# plt.ylabel("Total Bill ($)")
# plt.show()


# tips = sns.load_dataset("tips")
# order = ["Sun", "Sat", "Fri", "Thur"]
# palette = ["red", "pink", "lightblue", "blue"]
# sns.barplot(data=tips,x="day",y="total_bill",order=order,palette=palette)
# plt.title("Total Bill by Day (Custom)")
# plt.xlabel("Day")
# plt.ylabel("Total Bill ($)")
# plt.show()



iris = sns.load_dataset("iris")
sns.barplot(data=iris,x="species",y="sepal_length")
plt.title("Average Sepal Length by Species")
plt.xlabel("Species")
plt.ylabel("Sepal Length (cm)")
plt.show()