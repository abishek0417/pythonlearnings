import pandas as pd
import mysql.connector
config={'user':'root','password':'Starboy17','host':'localhost','database':'hr'}
connection=mysql.connector.connect(**config)
Employeedf=pd.read_sql("select * from Employees",connection)
print(Employeedf.to_string())
departmentdf=pd.read_sql("select * from departments",connection)
print(departmentdf.to_string())
empdeptdf=pd.merge(Employeedf,departmentdf,on='DEPARTMENT_ID',how='inner')
print(empdeptdf.to_string())
locationdf=pd.read_sql('select * from locations',connection)
print(locationdf.to_string())
empdeplocdf=pd.merge(empdeptdf,locationdf,on='LOCATION_ID',how='inner')
print(empdeplocdf.to_string())