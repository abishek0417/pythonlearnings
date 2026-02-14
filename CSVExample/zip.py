l=[1,2,3,4,5]
l1=['a','b','c','d']
o=list(zip(l,l1))# zip= only writen join pair
print(o)
o1=set(zip(l,l1))
print(o1)
o2=dict(zip(l,l1)) #in this l become key and l1 become value and it only allow 2 file to zip
print(o2)

weekdays=['sunday','monday','tuesday','wednesday','thursday','friday','saturday']
weekdaynum=[1,2,3,4,5,6,7]
weekdaytype=['holiday','workingday','workingday','workingday','workingday','workingday','holiday']
o4=list(zip(weekdays,weekdaynum,weekdaytype))
print(o4)
print()
o5=weekdays=['sunday','monday','tuesday','wednesday','thursday','friday','saturday']
weekdaynum=[1,2,3,4,5,6,7]
weekdaytype=['holiday','workingday','workingday','workingday','workingday','workingday','holiday']
o5=set(zip(weekdays,weekdaynum,weekdaytype))
print(o5)
print()
weekdays=['sunday','monday','tuesday','wednesday','thursday','friday','saturday']
weekdaytype=['holiday','workingday','workingday','workingday','workingday','workingday','holiday']
o6=dict(zip(weekdays,weekdaytype))
print(o6)
print()
#unzip = use zip(*) to unzip
a,b,c=zip(*o4)
print('a : ',a)
print('b : ',b)
print("c : ",c)