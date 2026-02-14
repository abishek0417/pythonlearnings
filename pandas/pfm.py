import matplotlib.pyplot as plt
import pandas as pd
df=pd.DataFrame()
print(df)
stu_list=[[1,'a',94],[2,'b',93],[3,'c',67],[4,'d',87],[5,'e',98]]
print(stu_list)
df1=pd.DataFrame(stu_list)
print(df1)
print()
df2=pd.DataFrame(stu_list,columns=['sno','name','avg'])
print(df2)
plt.figure(figsize=(15,6))
plt.plot(df2['name'],df2['avg'],marker='*',color='green')
plt.title('Student Average Wise')
plt.xlabel('Student_Name')
plt.ylabel('Avg_Mark')
plt.grid(True)
plt.show()


plt.bar(df2['name'],df2['avg'],color='green')
plt.title('Student Average Wise')
plt.xlabel('Student_Name')
plt.ylabel('Avg_Mark')
plt.grid(True)
#plt.show()

plt.barh(df2['name'],df2['avg'],color='green')#horizhontal
plt.title('Student Average Wise')
plt.xlabel('Student_Name')
plt.ylabel('Avg_Mark')
plt.grid(True)
#plt.show()
'''
plt.pie(df2['name'],df2['avg'],color='green')#pie
plt.title('Student Average Wise')
plt.xlabel('Student_Name')
plt.ylabel('Avg_Mark')
plt.grid(True)
plt.show()'''
