import csv
from tkinter import *
from tkcalendar import DateEntry
import os.path
root=Tk()
root.title('student registration')
root.geometry('500x500')

studentid=IntVar()
studentid.set('')
Label(root,text='studentid').grid(row=0,column=0)
Entry(root,textvariable=studentid,justify="right").grid(row=0,column=1)

studentname=StringVar()
Label(root,text='student_name').grid(row=1,column=0)
Entry(root,textvariable=studentname).grid(row=1,column=1)

mark1=IntVar()
mark1.set('')
Label(root,text='mark1').grid(row=2,column=0)
Entry(root,textvariable=mark1).grid(row=2,column=1)

mark2=IntVar()
mark2.set('')
Label(root,text='mark2').grid(row=3,column=0)
Entry(root,textvariable=mark2).grid(row=3,column=1)

mark3=IntVar()
mark3.set('')
Label(root,text='mark3').grid(row=4,column=0)
Entry(root,textvariable=mark3).grid(row=4,column=1)

stgender=IntVar()
Label(root,text='gender').grid(row=5,column=0)
Radiobutton(root,variable=stgender,text='Male',value=1).grid(row=5,column=1)
Radiobutton(root,variable=stgender,text='Female',value=2).grid(row=6,column=1)

statelist=['Tamilnadu','mumbai','delhi','kerala','andhara','kolkata']
Label(root,text='location').grid(row=7,column=0)
loc=StringVar()
loc.set('selectstate')
OptionMenu(root,loc,*statelist).grid(row=7,column=1)

Label(root,text='studentDOB').grid(row=8,column=0)
stdob=DateEntry(root)
stdob.grid(row=8,column=1)

email=StringVar()
Label(root,text='RegisterrEmailID').grid(row=9,column=0)
Entry(root,textvariable=email).grid(row=9,column=1)

Label(root,text='CourseIntrest').grid(row=10,column=0)
python=IntVar()
excel=IntVar()
mysql=IntVar()
Checkbutton(root,variable=python,text='Python',onvalue=1,offvalue=0).grid(row=10,column=1)
Checkbutton(root,variable=excel,text='Excel',onvalue=1,offvalue=0).grid(row=10,column=2)
Checkbutton(root,variable=mysql,text='Mysql',onvalue=1,offvalue=0).grid(row=10,column=3)

def savetofile():
    a=studentid.get()
    b=studentname.get()
    c=mark1.get()
    d=mark2.get()
    e=mark3.get()
    total=c+d+e
    avg=total/3
    if stgender.get()==1:
        f='male'
    else:
        f='female'
    location=loc.get()
    dob=stdob.get()
    emailid=email.get()
    cs=[]
    if python.get()==1:
        cs.append('python')
    if excel.get()==1:
        cs.append('Excel')
    if mysql.get()==1:
        cs.append('mysql')
    course='-'.join(cs)
    print(a,b,c,d,e,total,avg,f,location,dob,emailid,course)
    if os.path.isfile('student_registraion.csv'):
        with open('student_registraion.csv','a',newline='') as file:
            w=csv.writer(file)
            w.writerow([a,b,c,d,e,total,avg,f,location,dob,emailid,course])
    else:
        with open('student_registraion.csv', 'w', newline='') as file:
            w = csv.writer(file)
            w.writerow(['studentid','student_name','mark1','mark2','mark3','total','avg','gender','location','DOB','emailid','coursetaken'])
            w.writerow([a, b, c, d, e, total, avg, f, location, dob, emailid, course])
Button(root,text='submit',command=savetofile).grid(row=11,column=1)

root.mainloop()