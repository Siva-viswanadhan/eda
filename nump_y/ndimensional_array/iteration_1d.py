import numpy as np
a = np.array([1,2,3,4,56,7,8])
print(a)

for i in a:
    print(i)

print('.'*100,'\n')

b = np.array([[1,2,3,5],[1,2,6,20],[9,7,5,0],[1,2,3,4]])
print(b)

for i in b:
    for j in i:
        print(j)


print('.'*100,'\n')

for i in b:
    for j in i:
        if j%2==0:
            print(j)