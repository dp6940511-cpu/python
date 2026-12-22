import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# data=np.array([[10,20,30,40],[30,40,50,60],[50,60,70,80],[70,80,90,100]])
# sns.heatmap(data, annot=True, fmt='d', cmap='YlGnBu', cbar=True)
# plt.title('Basic Heatmap Example')
# plt.xlabel('features')
# plt.ylabel('samples')
# plt.show()


# data=np.array([[10,20,30,40],[30,40,50,60],[50,60,70,80],[70,80,90,100]])
# sns.heatmap(data, cmap='Blues')
# plt.title('Basic Heatmap Example')
# plt.xlabel('features')
# plt.ylabel('samples')
# plt.show()

# data=np.array([[10,20,30,40],[30,40,50,60],[50,60,70,80],[70,80,90,100]])
# sns.heatmap(data, cmap='YlOrRd',annot=True, fmt='d')
# plt.title('Basic Heatmap Example')
# plt.xlabel('features')
# plt.ylabel('samples')
# plt.show()

data=np.array([[10,20,30,40],[30,40,50,60],[50,60,70,80],[70,80,90,100]])
mask=np.triu(np.ones_like(data, dtype=bool))
sns.heatmap(data, cmap='coolwarm',annot=True, fmt='d', mask=mask)
plt.title('Basic Heatmap Example')
plt.xlabel('features')
plt.ylabel('samples')
plt.show()