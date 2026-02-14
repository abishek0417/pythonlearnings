'''clear
copy
from keys
get
items
keys
pop
popitem
setdefault
update
values'''
d={
    'id':1,
    'name':'besant',
    'location':'tambaram',
    'phone': 976467357943
}
d['duration']=6
print(d)
print(d.keys())     #keys
print(d.values())   #values
print(d.items())    #item
print(d.get('name'))  #get()
#or
print(d['name'])
print(d.popitem()) #popitem - this is used to remove last item
print(d.pop('location'))  #pop() - this to used to delete specific item
print(d)
print()
emp={'id':1,'name':'ABC','role':'data entry','salary':240000}
empupdate={'id':1,'phone':4529734625,'salary':2500000}
print(emp,empupdate)
emp.update(empupdate) #update - this is used to update if it have same key or it also used to update newdjan key
print(emp)

s1=['key1','key2','key3']
v=0
o=dict.fromkeys(s1,v)
print(o)

car={
    'year':1998,
    'brand':'ford',
    'model':'mustung',
    'colour':'black'
}
print(car)
car.setdefault('colour','white') #setdefault - if i didt set value it will get this value as default
print(car)

aadhar={
    'aadharnumber':'3463-3466-3899',
    'phone no':827358544,'phone no':98728709279, #if it have same key then i will written last key values only
    'address':'xyz no 19 '
}
print(aadhar)

#nested dict

student={
    'enroll id':12345,
    'name':'ABC',
    'phone':665876687,
    'course':{
        'course 1' : 'python',
        'course 2' : 'mysql',
        'course 3' : 'reactjs'
    }
}
print(student)
#to get specific key value
print(student['course'])
print(student['course']['course 1'])
print(student['course']['course 3'])
print(student['enroll id'])
