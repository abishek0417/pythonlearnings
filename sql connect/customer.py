import mysql.connector as m
from tabulate import tabulate
import csv
con=m.connect(host="localhost",user="root",password="Starboy17",database="python_db")
def insert(id,name,amount):
    res=con.cursor()
    sql="insert into customer_name (id,name,amount) value(%s,%s,%s)"
    user=(id,name,amount)
    res.execute(sql,user)
    con.commit()
    print("inserted successfully")
def update(id,name,amount,ui):
    res=con.cursor()
    sql="update customer_name set id=%s,name=%s,amount=%s where id=%s"
    user=(id,name,amount,ui)
    res.execute(sql,user)
    con.commit()
    print("updated successfully")
def select():
    res=con.cursor()
    sql="select * from customer_name"
    res.execute(sql)
    result=res.fetchall()
    with open("customer.csv",'w',newline='') as f:
        w=csv.writer(f)
        w.writerows(result)
    print(tabulate(result,headers=["Id","NAME","AMOUNT"]))
def delete(id):
    res=con.cursor()
    sql=f"delete from customer_name where id={id}"
    res.execute(sql)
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
        insert(id,name,amount)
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
