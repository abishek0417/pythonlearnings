a=1
'''while(a<11):
    if(a%2==0):
        print("even : ",a)
    a+=1'''

'''while(a<=10):
    b=1
    while(b<=10):
        print(a*b,end=" ")
        b+=1
    print()
    a+=1'''

'''n=15
c=1
for i in range(1,n):
    for j in range(1,i+1):
        print(c,end=" ")
        c+=1
    print()'''
'''i=1
c=1
while(i<=15):
    b=1
    while(b<=i):
        print(c,end=" ")
        c+=1
    i+=1
    print()'''
import random
a=(random.randint(1,10))
numbertoguess=a
flag=True
while(flag):
    n=int(input("enter the number to guess : "))
    if n==numbertoguess:
        print("correctly identify")
        flag=False
    elif n>numbertoguess:
        print("you entered bigger number")
    else:
        print("you entered smaller number ")




