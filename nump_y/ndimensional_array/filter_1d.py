import numpy as np

a = np.array([1,323,45,53,23,48,12,13,21])

b=a>45
print(b)

c=np.where(a>45)

print(a[c])