import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

days = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
temperature = [36.6, 37, 37.7,39,40.1,43,43.4,45,45.6,40.1,44,45,46.8,47,47.8]
df = pd.DataFrame({"Days":days, "Temperature":temperature})
sns.lineplot(x='Days', y='Temperature',data=df)
plt.show()