t=(1,4,2,3,5,6,2,4,4,2)
t2=('grape','orange','apple','banana')
print(t)
print(dir(t))
print(min(t))
print(max(t))
print(sum(t))
print(len(t))
print(t[1])
print(t[-3])
print(t[:])
print(t[:4])
print(t[2:])
print(t[2:5])
print(t.count(4))
print(t.index(3))
print(t.index(4))
print(min(t2))
t3=(1,2,3,4,5,6,7,8,9)
print(t3[::2])
print(t3[::-1])
a=(1,2,3,4,5)
print(a[3:0:-1])
init_tuple_a='a','b'
init_tuple_b=('a','b')
print(init_tuple_a==init_tuple_b)

init_tuple_c='1','2'
init_tuple_d=('3','4')
print(init_tuple_c+init_tuple_d)

l=[1,2,3]
print(l.__len__())
print(l[::-1])
print(l[::-1][2]) #2nd [] is index of 1st []
init_tuple=('python',)*(l.__len__() - l[::-1][2]) #try change [0] to 1,2
print(init_tuple)



