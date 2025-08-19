import numpy as np

a = np.arange(1,51)
b=a%2==0
c =a[b]

print(c.reshape([5,5]))