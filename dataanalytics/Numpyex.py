#single dimension
import numpy as np
l=[11,2,13,4,9]
print(l)
a=np.array(l)
print(a)
#add number in array
print(a+1)
#add number in list
o=[]
for z in range(len(l)):
    o.append(l[z]+1)
print(o)
print(a.ndim)
print(a.shape)
#two dimension
l1=[1,9,8],[11,2,3],[9,10,12]
print(l1)
b=np.array(l1)
print(b)
o1=[]
for x in range(len(l1)):
    temp=[]
    for y in range(len(l1[x])):
        temp.append(l1[x][y]+1)
    o1.append(temp)
print(o1)
print(b.ndim)
print(b.shape)
#three dimension
l2=[[[1,2],[3,4]],[[8,7],[17,2]],[[9,4],[11,14]]]
print(l2)
c=np.array(l2)
print(c)
print(c+1)
print(c.ndim)
print(c.shape)