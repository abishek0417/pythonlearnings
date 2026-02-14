from tkinter import *
root=Tk()
root.title('student')#title
root.geometry('400x400')#size of the box

Label(root,text="num1").grid(row=0,column=0)#text
non1=IntVar()#declaring a variable
non1.set('')#if we not declear this it will automatically return 0 and it only used for int not for str
Entry(root,textvariable=non1).grid(row=0,column=1)#textvariable

Label(root,text="num2").grid(row=1,column=0)#text
non2=IntVar()#declaring a variable
non2.set('')
Entry(root,textvariable=non2).grid(row=1,column=1)

Label(root,text='operator').grid(row=2,column=0)
opr=StringVar()
Entry(root,textvariable=opr).grid(row=2,column=1)

def result():
    a=non1.get()
    b=non2.get()
    c=opr.get()
    exp=str(a)+c+str(b)
    print(exp)
    re.set(eval(exp))
Button(root,text="result",command=result).grid(row=3,column=1)

Label(root,text='result').grid(row=4,column=0)
re=StringVar()
Entry(root,textvariable=re).grid(row=4,column=1)

root.mainloop()
