import numpy as np


a =np.array([[1,2,3,4,5],[6,7,8,9,10],[11,12,13,14,15],[16,17,18,19,20]])
print(a)
print(a.shape)
print('*'*100,'\n')

b = a.reshape(5,4)
print(b)
print(b.shape)
print('*'*100,'\n')


c=b.reshape(2,10)
print(c)
print(c.shape)
print('*'*100,'\n')


d=c.reshape(20)
print(d)
print(d.shape)
print('*'*100,'\n')

e=d.reshape(1,5,4)
print(e)
print(e.shape)
print(e.ndim)
print('*'*100,'\n')