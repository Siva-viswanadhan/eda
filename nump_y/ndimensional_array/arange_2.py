import numpy as np

a = np.arange(1,26)
print(a)

b = a.reshape(5,5)
print(b)


print('.'*100,'\n')
c= np.arange(1,21).reshape(1,5,4)
print(c)