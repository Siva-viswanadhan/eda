import numpy as np

a = np.array([[1,2,3,4,5],[6,7,8,9,10],[11,12,13,14,15],[16,17,18,19,20]])
print(a)

print('.'*100,'\n')

print(a[:2,:2])
print('.'*100,'\n')
print(a[1:3,:2])

print('.'*100,'\n')
print(a[1:4,2:5])

print('.'*100,'\n')

print(a[1::2,1:4:2])

print('.'*100,'\n')


print(a[::2,1::2])

print('.'*100,'\n')

print(a[:1,:5])
print('.'*100,'\n')

print(a[:,:1])