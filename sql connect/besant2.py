import csv
import mysql.connector
config={'user':'root','password':'Starboy17','host':'localhost','database':'student'}

st_id=input("Enter the Student Id")
st_name=input("Enter the Student Name")
st_Mark1=int(input("Enter the Mark1"))
st_Mark2=int(input("Enter the Mark2"))
st_Mark3=int(input("Enter the Mark3"))
def insertstu(st_id,st_name,st_Mark1,st_Mark2,st_Mark3):
    connection = mysql.connector.connect(**config)
    cursor = connection.cursor()
    sql=f"insert into studnet values ({st_id},'{st_name}',{st_Mark1},{st_Mark2},{st_Mark3})"
    print(sql)
    cursor.execute(sql)
    connection.commit()
    cursor.close()
insertstu(st_id,st_name,st_Mark1,st_Mark2,st_Mark3)

def readallst():
    connection = mysql.connector.connect(**config)
    cursor = connection.cursor()
    sql="select * from studnet"
    cursor.execute(sql)
    result=cursor.fetchall()
    with open('besant2.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerows(result)
    for i in result:
        print(i)
readallst()

'''def readsingst(id):
    connection = mysql.connector.connect(**config)
    cursor = connection.cursor()
    sql=f"select * from studtest where st_id like {id}"
    cursor.execute(sql)
    for a in cursor.fetchall():
        print(a)
#readsingst(2)
def deletesin(id):
    connection = mysql.connector.connect(**config)
    cursor = connection.cursor()
    sql=f"delete from studtest where st_id='{id}'"
    cursor.execute(sql)
    connection.commit()
    cursor.close()
#deletesin(78)
#readallst()
def deleteall():
    connection = mysql.connector.connect(**config)
    cursor = connection.cursor()
    sql = f"delete from studtest"
    cursor.execute(sql)
    connection.commit()
    cursor.close()
#deleteall()
#readallst()
def updatest(id,**args):
    connection = mysql.connector.connect(**config)
    cursor = connection.cursor()
    updatestam=""
    for k,v in args.items():
        print(k,v)
        if(isinstance(v,int)):
            updatestam+=k
            updatestam+="="
            updatestam+=str(v)
        else:
            updatestam+=k
            updatestam+="="
            updatestam+="'"
            updatestam+=v
            updatestam+="'"
        updatestam+=","
    print(updatestam)
    updatestam = updatestam[:-1]
    sql=f"update studtest set {updatestam} where st_id={id}"
    print(sql)
    cursor.execute(sql)
    connection.commit()
    cursor.close()
#updatest(6,st_name='karthi',st_Mark1=97,st_Mark3=57)
readallst()
'''