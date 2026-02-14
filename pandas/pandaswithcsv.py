'''select
region
avg
from
groupby'''
import matplotlib.pyplot as plt
import pandas as pd
df1=pd.read_csv(r'samplesuperstore.csv')
'''print(df1)
print(df1.to_string())#to-string to avoid that inbetween ... line
print(df1.head(5).to_string()) #head is to show top 5rows
print(df1.tail(5).to_string())#tail is used to see last 5 rows'''

regionwisesale=df1.groupby('Region')['Sales'].sum()       #(sum,min,max,mean)
print(regionwisesale)
regionwisesale.plot.bar()
plt.show()

regionwisesaleandprofit=df1.groupby('Region')[['Sales','Profit']].sum()       #(sum,min,max,mean)
print(regionwisesaleandprofit)
regionwisesaleandprofit.plot(kind='bar')
plt.show()

regionwisespq=df1.groupby('Region')[['Sales','Profit','Quantity']].sum()       #(sum,min,max,mean)
print(regionwisespq)
regionwisespq.plot(kind='bar')
plt.show()

regionwisesaleandprofit=df1.groupby('Region')[['Sales','Profit','Quantity']].sum()       #(sum,min,max,mean)
print(regionwisesaleandprofit)
regionwisesaleandprofit.plot.bar(subplots=True) #if we not mention bar i will assume as a line
plt.show()

regionwisesaleandprofit=df1.groupby('Region')[['Sales','Profit','Quantity']].sum()       #(sum,min,max,mean)
print(regionwisesaleandprofit)
regionwisesaleandprofit.plot.barh(subplots=True) #if we not mention bar i will assume as a line
plt.show()

regionwisesaleandprofit=df1.groupby('Region')[['Sales','Profit','Quantity']].sum()       #(sum,min,max,mean)
print(regionwisesaleandprofit)
regionwisesaleandprofit.plot.barh(title=['reagionVSsale','RegionVSprofit','RegionVSsales'],subplots=True) #if we not mention bar i will assume as a line
plt.show()

regionwisesaleandprofit=df1.groupby('Region')[['Sales','Profit','Quantity']].sum()       #(sum,min,max,mean)
print(regionwisesaleandprofit)
regionwisesaleandprofit.plot.barh(title=['reagionVSsale','RegionVSprofit','RegionVSsales'],legend=False,  subplots=True,color=['red','green','orange']) #legend mean that color box
plt.show()
regionwisesaleandprofit.to_csv('output.csv')

regionwisesaleandprofit=df1.groupby('Region')[['Sales','Profit','Quantity']].sum()       #(sum,min,max,mean)
print(regionwisesaleandprofit)
regionwisesaleandprofit.plot.area(title=['reagionVSsale','RegionVSprofit','RegionVSsales'],legend=False,  subplots=True,color=['red','green','orange'])
plt.show()


