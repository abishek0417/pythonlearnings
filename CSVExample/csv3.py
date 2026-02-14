import csv
import os.path
fileex=os.path.isfile('studentfinal.csv') #isfile()-to check wheather the file is exist or not
print(fileex)
id=int(input("enter the student id : "))
name=input("enter the student name : ")
mark1=int(input("enter the mark1 : "))
mark2=int(input("enter the mark2 : "))
mark3=int(input("enter the mark3 : "))
total=mark1+mark2+mark3
avg=total/3
if mark1<35 or mark2<35 or mark3<35:
    if mark1<35 and mark2<35 and mark3<35:
        grade="failed in all subject"
    elif mark1<35 and mark2<35:
        grade="failed in mark 1 and 2"
    elif mark2<35 and mark3<35:
        grade="failed in mark 2 and 3"
    elif mark1<35 and mark3<35:
        grade="failed in mark 1 and 3"
    elif mark1<35:
        grade="failed in mark1"
    elif mark2<35:
        grade="failed in mark2"
    else:
        grade="failed in mark3"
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
    print(id, name, mark1, mark2, mark3, total, avg, grade)

if(fileex):
    with open('studentfinal.csv','a',newline='')as file:
        w=csv.writer(file)
        w.writerow([id, name, mark1, mark2, mark3, total, avg, grade])
else:
    with open('studentfinal.csv', 'a', newline='') as file:
        w = csv.writer(file)
        w.writerow(['id', 'name', 'mark1', 'mark2', 'mark3', 'total', 'avg', 'grade'])
        w.writerow([id, name, mark1, mark2, mark3, total, avg, grade])