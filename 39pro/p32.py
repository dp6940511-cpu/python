import numpy as np
a=np.array([1,2,3,4,5,6,7,8,9,None])
b=np.nanmean(a)
a[np.isnan(a)]=b
print(a)