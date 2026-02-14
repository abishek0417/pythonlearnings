import numpy as np
l=[[3,5,6],[2,4,8],[9,8,7]]
print(l)
x=np.array(l)
print(x)
print(np.sum(x))        #sum of all num inside an array
print(np.sum(x,axis=1)) #sum of all row here axis=1 is row
print(np.sum(x,axis=0)) #sum of all col here axis=1 is col

print(np.ndim(x))
print(x.sum())
print(x.mean())
print(x.min())
print(x.max())
print(x.cumsum())       #add one by one
print(np.argmax(x))     #to find max value index
print(np.argmax(x,axis=1))#find row max value's index
print(np.argmax(x,axis=0)) #find col max value's index
a=np.arange(5,20,2) #start stop step if i pass three values
print(a)
b=np.arange(76) #if i pass only one value it will consider it as stop value and start value would be 0
print(b)
c=np.linspace(0,10,5) #start ,stop and how many num we want
print(c)
o=np.zeros((5)) #single dimensional array
print(o)
o1=np.zeros((5,3)) #5x3
print(o1)
o2=np.ones((5,3)) #5x5
print(o2)
o3=np.full((7,4),5) #7x4 filling with 5
print(o3)
t1=np.full((4,4),True) #4x4 True
print(t1)
print(type(t1))
t2=np.full_like(o1,77) #o1=5x3 filling with 77
print(t2)
y=np.tile(3,4)  #value = 3 and repeat = 4
print(y)
y1=np.tile(17,(5,4)) #value=17 and repeat = 5x4 and in titl we should only give 1 value
print(y1)
y2=np.repeat([1,2,3,4],4) #each value repeat 4times and in repeat we can give multiple value
print(y2)
print(x)
y3=np.repeat(x,2,1) #repeat each value 2 time in x-axis
print(y3)
y4=np.repeat(x,2,0) #repeat each value 2 time in y-axis
print(y4)
y5=np.eye(3,4) #identity matters
print(y5)
y6=np.eye(4,4)
print(y6)
y7=np.identity(7) # here 7 = 7x7
print(y7)
y8=np.diag([4,8,9,11]) #here we can give diaganal value
print(y8)

A=np.array([[1,2,3],[4,5,6],[7,8,9]])
print(A)
B=A
print(B)
print(np.shares_memory(A,B)) #a is sharing b if we change B also if will affect A
B[0,0]=1000
print(B)
print(A)
A[1,1]=500
print(A)
print(B)
C=A.copy() # if we use this methon it only change c it will not affect a
print(np.shares_memory(A,C))
C[2,1]=700
print(C)
print(A)
print(A is B)
print(A is C)

randomnum=np.random.random((2,3)) #randomly gives 2x3 array
print(randomnum)

randomint=np.random.randint(5,25,(5,5)) # limit is 5 to 25 and size is 5x5
print(randomint)

randex=np.random.rand(4,3) # this is also another way to create random number
print(randex)

array=np.array([[1,2],[3,0],[0,6]])
print(array)

print([each for each in array.flat]) #to write array value in singlerow
print([array.flatten()])
print(np.flatnonzero(array)) #return nonzero index values here 1,2,3,6 are nonzero so it will written those index
print(np.ravel(array)[np.flatnonzero(array)]) #if we want both values and index we shoud used np.ravel in fornt of np.flatnonzero

array1=np.array([[2,3,4],[1,2,3],[5,6,7]])
print(array1)
print(array1[0,1])#index value
print(array1[2,1])
print(array1[2])#here we did't give col so it will return 2 row
print()
print(array1[:,1])#it will give middle value from row

print(array1[0:2,1])
print(array1[::-1])#it will reverse
print(array1[::-1,::-1]) #it will reverse row and reverse col
print(array1)
print(array1[[0,1],[1,1]])
print(array1[[1,0,1],[1,0,2]]) # 1,1  0,0   1,2
d=np.arange(25).reshape(5,5)
print(d)
e=np.arange(75).reshape(5,5,3) #it have 5 rows inside that it have 5 rows 3 col
print(e)
randomnum=np.random.randint(7,21,(20)) # randomvalue 7 to 21
print(randomnum)
print()
uniquevalue=np.unique(randomnum)
print(uniquevalue)
print()
uniquevalue,count=np.unique(randomnum,return_counts=True)
print(uniquevalue)
print(count)