# import math
# x=math.sqrt(625)
# print(x) 

import pandas as pd
import numpy as np

a={'name':['dev','div','divy'],'s1':[22,33,44],'s2':[22,33,44],'s3':[22,33,44]}
df=pd.DataFrame(a)
print(df)

print(df[df['total']])