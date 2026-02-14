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
def update(id,name,amount,ui):
    res=con.cursor()
    sql="update customers set id,name,amount where id = %s"
    user=(ui,)
    res.execute(sql,user)
    con.commit()
    print("updated successfully")
def select():
    res=con.cursor()
    sql="select * from customers"
    res.execute(sql)
    result=res.fetchall()
    print(tabulate(result,headers=["Id","NAME","AMOUNT"]))
def delete(id):
    res=con.cursor()
    sql="delete from customers where id=%s"
    user=(id,)
    res.execute(sql,user)
    con.commit()
    print("Deleted successfully")
while True:
    print("1.insert value")
    print("2.update value")
    print("3.select all")
    print("4.delete value")
    print("5.Quit")
    choice=int(input("Enter your choice : "))
    if choice==1:
        id=int(input("Enter the ID : "))
        name=input("Enter the name : ")
        amount=int(input("Enter the amount : "))
        address=input("Enter the address : ")
        phone_no=int(input("Enter phone no : "))
        date_of_deposit=input("Enter the date : ")
        insert(id,name,amount,address,phone_no,date_of_deposit)
    elif choice==2:
        id = int(input("Enter the ID : "))
        name = input("Enter the name : ")
        amount = int(input("Enter the amount : "))
        ui=int(input("Enter the id to update : "))

        update(id, name, amount,ui)
    elif choice==3:
        select()
    elif choice==4:
        id=int(input("Enter the ID : "))
        delete(id)
    elif choice==5:
        quit()
    else:
        print("Invalid input")
