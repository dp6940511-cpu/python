import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# tips = sns.load_dataset("tips")
# sns.histplot(tips["total_bill"])
# plt.title("Histogram of Total Bill")
# plt.ylabel("Count")
# plt.xlabel("Total Bill ($)")
# plt.show()


# tips = sns.load_dataset("tips")
# sns.histplot(tips["total_bill"], bins=60, kde=False)
# plt.title("Histogram of Total Bill")
# plt.ylabel("Count")
# plt.xlabel("Total Bill ($)")
# plt.show()


# tips = sns.load_dataset("tips")
# sns.histplot(tips["total_bill"], bins=60, kde=True)
# plt.title("Histogram of Total Bill")
# plt.ylabel("Count")
# plt.xlabel("Total Bill ($)")
# plt.show()

# tips = sns.load_dataset("tips")
# sns.histplot(data=tips,x="total_bill", hue='sex', palette='Set2', kde=True)
# plt.title("Histogram of Total Bill")
# plt.ylabel("Count")
# plt.xlabel("Total Bill ($)")
# plt.show()

# tips = sns.load_dataset("tips")
# sns.histplot(tips["total_bill"], log_scale=True)
# plt.title("Histogram of Total Bill")
# plt.ylabel("Count")
# plt.xlabel("Total Bill ($)")
# plt.show()

iris = sns.load_dataset("iris")
sns.histplot(iris["sepal_length"], kde=True)
plt.title("Average Sepal Length by Species")
plt.ylabel("Count")
plt.xlabel("Sepal Length (cm)")
plt.show()