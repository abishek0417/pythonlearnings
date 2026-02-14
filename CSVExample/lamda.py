prline=lambda : '-------'  #variable = lambda argument : expression  -> syntax
print(prline())
s=lambda a:a**2
print(s(2)) #this 2 will assined to s then that assinged to a

#(a+b)^2 =a^2 + b^2 +2ab
absq=lambda a,b : (a**2)+(b**2)+(2*a*b) # -> 4 + 9 + 12 = 25
print(absq(2,3))
print()
import math
a=lambda r:(math.pi)*(r**2) #-> pi.r^2
for i in range(1,11):
 print(a(i))
print()
avg=lambda a=2,b=4,c=7:(a+b+c)/3
print(avg(1,1,1))
print(avg(2,3,5))
print(avg())# -> if we did't assign any value it will written default value
