import numpy as np
'''
sl=[]
a=int(input("Enter the no of students"))
for x in range (1,a+1):
    mark=int(input(f"Enter the Mark for Student {x}:"))
    sl.append(mark)
print(sl)
sa=np.array(sl)
print(sa)
print(sa+1)

a=int(input("Enter the no of students"))
b=int(input("Enter the No of Subject"))
sl=[]
for x in range(1,a+1):
    temp=[]
    for y in range(1,b+1):
        mark=int(input(f"Enter the Student {x} and for a subject {y}:"))
        temp.append(mark)
    sl.append(temp)
print(sl)
c=np.array(sl)
print(c)'''

a=int(input("Enter the Semester"))
b=int(input("Enter the Students"))
c=int(input("Enter the Subjects"))
se=[]
for x in range(1,a+1):
    su=[]
    for y in range(1,b+1):
        st=[]
        for z in range(1,c+1):
            mark=int(input(f"Enter the Student Semester={x} and the Students={y} and the Mark:{z}"))
            st.append(mark)
        su.append(st)
    se.append(su)
print(se)
h=np.array(se)
print(h)