import numpy as np

a=np.array([[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]])
print(a)
print(a.shape)
print('*'*100,'\n')

b = a.reshape(16)
print(b)
print(b.shape)
print('*'*100,'\n')

c= b.reshape(1,2,8)
print(c)
print(c.shape)
print('*'*100,'\n')

