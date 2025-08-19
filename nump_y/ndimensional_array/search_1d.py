import numpy as np

a = np.array([1,2,3,5,6,7,9,0])

b = np.where(a==9)
print(b)

c = np.where(a%2==0)
print(c)