import numpy as np
a = np.array([[1,2,3],[4,5,6],[7,8,9]])
print(a)


b = np.sum(a)
print(b)


print('.'*100,'\n')
c = np.sum(a,axis =0) #---> column wise sum
print(c)

print('.'*100,'\n')

d = np.sum(a,axis =1) #----> row wise sum
print(d)
print('.'*100,'\n')