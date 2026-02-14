from tkinter import *
root=Tk()
root.title("calculator")
root.geometry("400x400")
cal=StringVar()
operator=''

def btnclick(numbers):
    global operator
    operator+=str(numbers)
    cal.set(operator)
    print(operator)

def clear():
    cal.set('')

def equal():
    global operator
    sumup=str(eval(operator))
    cal.set(sumup)
    operator=""

cb=Entry(root,width=23,textvariable=cal)
cb.grid(columnspan=6)

b7=Button(root,padx=16,pady=16,text='7',command=lambda: btnclick(7))
b7.grid(row=1,column=0)

b8=Button(root,padx=16,pady=16,text='8',command=lambda: btnclick(8))
b8.grid(row=1,column=1)

b9=Button(root,padx=16,pady=16,text='9',command=lambda: btnclick(9))
b9.grid(row=1,column=2)

bD=Button(root,padx=16,pady=16,text='/',command=lambda: btnclick("/"))
bD.grid(row=1,column=3)

#__________________________2line
b4=Button(root,padx=16,pady=16,text='4',command=lambda: btnclick(4))
b4.grid(row=2,column=0)

b5=Button(root,padx=16,pady=16,text='5',command=lambda: btnclick(5))
b5.grid(row=2,column=1)

b6=Button(root,padx=16,pady=16,text='6',command=lambda: btnclick(6))
b6.grid(row=2,column=2)

bm=Button(root,padx=16,pady=16,text='X',command=lambda: btnclick('*'))
bm.grid(row=2,column=3)

#__________________________3line

b1=Button(root,padx=16,pady=16,text='1',command=lambda: btnclick(1))
b1.grid(row=3,column=0)

b2=Button(root,padx=16,pady=16,text='2',command=lambda: btnclick(2))
b2.grid(row=3,column=1)

b3=Button(root,padx=16,pady=16,text='3',command=lambda: btnclick(3))
b3.grid(row=3,column=2)

bS=Button(root,padx=16,pady=16,text='-',command=lambda: btnclick('-'))
bS.grid(row=3,column=3)

#_______________________4line

b0=Button(root,padx=16,pady=16,text='0',command=lambda: btnclick(0))
b0.grid(row=4,column=0)

bp=Button(root,padx=16,pady=16,text='.',command=lambda: btnclick('.'))
bp.grid(row=4,column=1)

bA=Button(root,padx=16,pady=16,text='+',command=lambda: btnclick('+'))
bA.grid(row=4,column=2)

be=Button(root,padx=16,pady=16,text='=',command=lambda: equal())
be.grid(row=4,column=3)
root.mainloop()