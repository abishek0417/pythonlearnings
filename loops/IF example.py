a=7
b=3
if a!=b:
    print("i will print")

a=int(input("enter the age : "))
if a>=18:
    print("eligible")
else:
    print("not eligible")

n=int(input("Enter the number : "))
if n<100:
    print("number is lesser than 100")
elif n>=100 and n<=1000:
    print("number is between 100 and 1000")
elif n>=1001 and n<=100000:
    print("number is bewteen 1001 and 100000")
else:
    print("number is greater than 100000")
n=input("enter your nationality : ").lower()
age=int(input("enter your age : "))
if n=="indian":
    if age>=18:
        print("eligible")
    else:
        print("not eligible")
else:
    print("not eligible")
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
print(id,name,mark1,mark2,mark3,total,avg,grade)