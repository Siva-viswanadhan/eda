import numpy as np
a= np.array([1,2,4,0,5,10,-1])
print(a)
c = np.sort(a)
print(c)

b = np.argsort(a)
print(b)

c= np.array([[1,2,3,5],[1,2,6,20],[9,7,5,0],[1,2,3,4]])
print('.'*100,'\n')
d = np.argsort(c)
print(d)
print('.'*100,'\n')

e = np.argsort(c,axis=0)
print(e)