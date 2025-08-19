import numpy as np

a=np.array([[1,2,3,4],[5,6,7,8],[9,10,11,12]])
print(a)

print('*' * 100,'\n')

b=a.reshape(4,3)
print(b)
print(b.shape)

print('*' * 100,'\n')

c=b.reshape(6,2)
print(c)