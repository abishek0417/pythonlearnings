''' | = union
    & = intersection
    - = difference
    ^ = symmetric diff
    remove
    add'''




s3={1,2,3,4,5,6}
s4={1,3,5,7,8,9,10}
s5={1,7,3,10,11,12}
o1=s3.union(s5,s4)
print(o1)

k1=s3.intersection(s4,s5)
print(k1)

k2=s3&s4
print(k2)

o2=s4.difference(s3)
print(o2)#this will give diff of s3

o3=s3-s4 #to find diff using symbol
print(o3)

o4=s3^s4 # this is to find two diff this is called symmetric diff
print(o4)

o5=s3.symmetric_difference(s4)
print("helo",o5)

o6=o5.symmetric_difference(s5)
print(o6)

o7=set()
o7.add(8)
o7.add("a")
o7.add(5)
print(o7)

#difference between discard vs remove
#both are same used to remove but the diff is when
#discard using if you give element which is not inside the set it wont give error
#but if you use remove it will give error
s7={1,2,3,7,9}
s8={11,12,13,14}
print(s7.discard(11))
#print(s7.remove(11))
s7.pop()
print(s7)

print(s7.isdisjoint(s8))#return true if both set have diff element

#issubset it is used to find does comparing elemnet have same elemnt in it
s14={1,2,3}
s15={1,2,3,4,5}
print(s14.issubset(s15))
print(s15.issubset(s14))

print(s14.issuperset(s15))
print(s15.issuperset(s14))

s16={1,2,3,4}
s17={9,3,14,12}
o=s16.difference(s17)
print(o)
s16.difference_update(s17) #this will find the diff and store that diff in that obj
print(s16)

s18={1,2,3}
s19={'a','b',1,2}
print(s18,s19)
s18.update(s19)
print(s18,s19)

cast_2022={'a','b','c','d'}
cast_2023={'a','c','z','t','d'}
cast_2024={'c','z','t','e','b'}
print(cast_2022.intersection(cast_2023,cast_2024))#identity customer whose purchase order in all three years
print(cast_2022.difference(cast_2023))#order in 2022 not in 2023
print(cast_2022.union(cast_2023,cast_2024))#identy all unique customers