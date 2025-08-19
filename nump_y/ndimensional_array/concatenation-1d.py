import numpy as np

a= np.array([1,2,4,6,7,9])
b= np.array([1,25,4,61,7,90])

c =np.concatenate([a,b])
print(c)
print('.'*100,'\n')

d= np.array([[1,2,3,5],[1,2,6,20],[9,7,5,0],[1,2,3,4]])
e =np.array([[1,22,3,15],[1,2,16,20],[9,70,5,0],[1,0,3,9]])

f =np.concatenate([d,e])
print(f)

g=np.concatenate([d,e],axis=1)
print(g)