import csv
st=[]
for a in range(2):
    stl=[]
    id = int(input("enter the student id : "))
    name = input("enter the student name : ")
    mark1 = int(input("enter the mark1 : "))
    mark2 = int(input("enter the mark2 : "))
    mark3 = int(input("enter the mark3 : "))
    total = mark1 + mark2 + mark3
    avg = total / 3
    if mark1 < 35 or mark2 < 35 or mark3 < 35:
        if mark1 < 35 and mark2 < 35 and mark3 < 35:
            grade = "failed in all subject"
        elif mark1 < 35 and mark2 < 35:
            grade = "failed in mark 1 and 2"
        elif mark2 < 35 and mark3 < 35:
            grade = "failed in mark 2 and 3"
        elif mark1 < 35 and mark3 < 35:
            grade = "failed in mark 1 and 3"
        elif mark1 < 35:
            grade = "failed in mark1"
        elif mark2 < 35:
            grade = "failed in mark2"
        else:
            grade = "failed in mark3"
    else:
        if total >= 290:
            grade = "A"
        elif total < 290 and total >= 275:
            grade = "B"
        elif total < 275 and total >= 250:
            grade = "C"
        elif total < 250 and total >= 200:
            grade = "D"
        else:
            grade = "E"
    stl.append(id)
    stl.append(name)
    stl.append(mark1)
    stl.append(mark2)
    stl.append(mark3)
    stl.append(total)
    stl.append(avg)
    stl.append(grade)
    st.append(stl)
with open('studenttop1.csv', 'a',newline='') as file:  # a-is append write and if we use w it will erase the old and written the value
    w = csv.writer(file)
    w.writerow(['id','name','mark1','mark2','mark3','total','avg','grade'])
    w.writerows(st)
print(st)