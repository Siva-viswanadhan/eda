import numpy as np

a = np.array([[1,2,3,4,5],[6,7,8,9,10],[11,12,13,14,15],[16,17,18,19,20]])

maxx = np.max(a)
print(maxx)


maxx1 = np.max(a,axis = 0)
print(maxx1)

maxx2 = np.max(a,axis = 1)
print(maxx2)