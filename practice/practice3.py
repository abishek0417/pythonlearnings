from tkinter import *
from tabulate import tabulate
import mysql.connector
root=Tk()
root.title("detail")
root.geometry('400x400')

def data():
    id = enter_id.get()
    a = []
    if chlab.get() == 1:
        print("male")
    else:
        print("female")
    if python.get() == 1:
        a.append("python")
    if mysq.get() == 1:
        a.append("mysql")
    print(a)
    print(OP.get())
    con=mysql.connector.connect(
        host='localhost',
        user='root',
        password='Starboy17',
        database='pratice'
    )
    cursor=con.cursor()
    sql=f'select name,age from students where id = {id}'
    cursor.execute(sql)
    result=cursor.fetchall()
    print(tabulate(result,headers=['name','age']))
    print()
    suclab.config(text=result)
    cursor.close()



enter_id=IntVar()
Label(root,text="Enter Id").grid(row=0,column=0,pady=20)
Entry(root,textvariable=enter_id).grid(row=0,column=1)

chlab=IntVar()
chla=Label(root,text="gender")
chla.grid(row=2,column=0)
ch=Radiobutton(root,text="male",value=1)
ch.grid(row=2,column=1)
ch=Radiobutton(root,text="female",value=2)
ch.grid(row=2,column=2)

python=IntVar()
mysq=IntVar()
course=Label(root,text="course")
course.grid(row=3,column=0)
py=Checkbutton(root,variable=python,text="python",onvalue=1,offvalue=0)
py.grid(row=3,column=1)
ms=Checkbutton(root,variable=mysq,text="mysql",onvalue=1,offvalue=0)
ms.grid(row=3,column=2)

state=['tamilnadu','kerala','mumbai']
OP=StringVar()
OP.set("select")
oplab=Label(root,text="state")
oplab.grid(row=4,column=0)
op=OptionMenu(root,OP,*state)
op.grid(row=4,column=1)

Button(root,text='submit',command=data).grid(row=5,column=1)

suclab=Label(root,text="")
suclab.grid(row=6,column=1)



root.mainloop()
