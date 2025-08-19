import numpy as np

a = np.array([[1,2,3,5],[1,2,6,20],[9,7,5,0],[1,2,3,4]])
print(a)

print('.'*100,'\n')
b = np.sort(a)    #---> row wise
print(b)

print('.'*100,'\n')
c = np.sort(a,axis = 0)
print(c)    #---> column wise sort

print('.'*100,'\n')

d = np.argmax(a)
print(d)

e = np.argmax(a,axis = 0)  #---->column
print(e)
print('.'*100,'\n')

f = np.argmax(a,axis = 1)  #---> row
print(f)

print('.'*100,'\n')

g = np.argmin(a,axis = 1)
print(g)
print('.'*100,'\n')

h = np.argmin(a,axis = 0)
print(h)


print('.'*100,'\n')
print('arg sort')




