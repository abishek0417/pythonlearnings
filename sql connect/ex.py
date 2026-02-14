import csv
import mysql.connector as m
from tabulate import tabulate
con=m.connect(host="localhost",user="root",password="Starboy17",database="python_db")
def insert(id,name,amount,address,phone_no,date_of_deposit):
    res=con.cursor()
    sql="insert into customers (id,name,amount,address,phone_no,date_of_deposit) value(%s,%s,%s,%s,%s,%s)"
    user=(id,name,amount,address,phone_no,date_of_deposit)
    res.execute(sql,user)
    con.commit()
    print("inserted successfully")
def select():
    res=con.cursor()
    a="select * from customers"
    res.execute(a)
    result=res.fetchall()
    print(tabulate(result,headers=['ID','NAME','ADDRESS','AMOUNT','PHONE_NO','DATE']))
    with open("ex.csv",'w',newline='') as f:
        w=csv.writer(f)
        w.writerows(result)
def delete(id):
    res=con.cursor()
    d=f"delete from customers where id ={id}"
    res.execute(d)
    con.commit()
    print("successfully deleted")
while True:
    print("1.insert value")
    print("2.select all")
    print("3.delete value")
    print("4.quit")
    choice=int(input("Enter your choice : "))
    if choice==1:
        id=int(input("Enter the ID : "))
        name=input("Enter the name : ")
        amount=int(input("enter the amount : "))
        address=input("enter the address : ")
        phone_no=int(input("enter the phone_no : "))
        date_of_deposit=input("enter the date : ")
        insert(id,name,amount,address,phone_no,date_of_deposit)
    elif choice==2:
        select()
    elif choice==4:
        quit()
    elif choice==3:
        id=int(input("Enter the ID to delete : "))
        delete(id)
    else:
        print("Invalid input")
