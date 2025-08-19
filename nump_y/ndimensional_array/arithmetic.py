import numpy as np

a = np.array([[1,2,3],[4,5,6],[7,8,9]])
b = np.array([[10,11,12],[13,14,15],[16,17,18]])
print(a)
print('.'*100,'\n')
print(b)

print('.'*100,'\n')
print('addition \n')

c=np.add(a,b)
print(c)
print('.'*100,'\n')

print('subtraction \n')

d= np.subtract(b,a)
print(d)

print('.'*100,'\n')
print('multiplication \n')

e = np.multiply(a,b)
print(e)
print('.'*100,'\n')

print('division \n')
f = np.divide(a,b)
print(f)
print('.'*100,'\n')


print('square \n')
g = np.square(a)
print(g)


h = np.square(b)
print(h)
print('.'*100,'\n')

print('square root \n')


i = np.sqrt(a)
print(i)