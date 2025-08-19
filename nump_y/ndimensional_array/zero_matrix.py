import numpy as np
a = np.zeros([5,5],dtype=int )
print(a)

print('\n 1d')

b = np.zeros([5],dtype=int )
print(b)
print('dimension:',b.ndim)


print('\n 3d')

c = np.zeros([3,5,5],dtype=int )
print(c)
print(c.ndim)
print(c.size)