import pandas as pd
import mysql.connector
import matplotlib.pyplot as plt
config={'user':'root','password':'Starboy17','host':'localhost','database':'hr'}
connection=mysql.connector.connect(**config)
Employeedf=pd.read_sql("select * from Employees",connection)
#print(Employeedf.to_string())
departmentdf=pd.read_sql("select * from departments",connection)
#print(departmentdf.to_string())

empdeptdf=pd.merge(Employeedf,departmentdf,on='DEPARTMENT_ID',how='inner')
#print(empdeptdf.to_string())
locationdf=pd.read_sql('select * from locations',connection)
#print(locationdf.to_string())
empdeplocdf=pd.merge(empdeptdf,locationdf,on='LOCATION_ID',how='inner')
print(empdeplocdf.to_string())

citywiseemp=empdeplocdf.groupby('CITY')['EMPLOYEE_ID'].count()
print(citywiseemp)
citywiseemp.plot(kind='pie')
plt.show()
empd=Employeedf.groupby('DEPARTMENT_ID')[['SALARY','COMMISSION_PCT']].sum()
print(empd)
empd.plot(kind='bar')
plt.show()