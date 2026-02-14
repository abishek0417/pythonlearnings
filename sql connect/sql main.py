import mysql.connector as m
import csv
db=m.connect(user='root',host='localhost',password='Starboy17',database='python_db')
mycursor=db.cursor()
sql="select * from customers"
mycursor.execute(sql)
result=mycursor.fetchall()
print(result)
with open('sqlmain.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['id','name','address','amount','phone_no','date'])
    w.writerows(result)