import csv
import os.path
import mysql.connector as m
con=m.connect(host='localhost',user='root',password='Starboy17',database='atm')
def select(pin):
    cursor = con.cursor()
    sql = f"select name,pin from userinfo where pin={pin}"
    cursor.execute(sql)
    result = cursor.fetchall()
    with open('sql.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerows(result)
    for i in result:
        print(i)
def insert(name,accno,pin,balance):
    cursor=con.cursor()
    sql=f"insert into userinfo(name,accno,pin,balance) values('{name}',{accno},{pin},{balance})"
    cursor.execute(sql)
    con.commit()
    print("successfully inserted")

def update(change,id,name,accno,pin,balance):
    cursor = con.cursor()
    sql = f"update userinfo set id={id},name='{name}',accno={accno},pin={pin},balance={balance} where id={change}"
    cursor.execute(sql)
    con.commit()
    print("updated successfully")
while True:
    a=int(input("enter the number : "))
    if a==1:
        pin=int(input("enter the pin : "))
        select(pin)
    elif a==2:
        name=str(input("Enter the name : "))
        accno=int(input("Enter the accNo : "))
        pin=int(input("Enter the pin : "))
        balance=int(input("Enter the Balance : "))
        insert(name,accno,pin,balance)
    elif a==3:
        change=int(input("enter the id to change : "))
        id=int(input("enter the id : "))
        name=str(input("Enter the name : "))
        accno=int(input("Enter the accNo : "))
        pin=int(input("Enter the pin : "))
        balance=int(input("Enter the Balance : "))
        update(change,id,name,accno,pin,balance)
    elif a==4:
        quit()
