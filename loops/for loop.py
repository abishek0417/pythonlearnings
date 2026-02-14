n=5
for i in range(1,n+1):
    for j in range(1,i+1):
        print(i,end=" ")
    print()
print()
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()
print()
for i in range(1,n+1):
    for j in range(1,i+1):
        print(i+j,end=" ")
    print()
print()
c=1
for i in range(1,n+1):
    for j in range(1,i+1):
        if c%2:
            print("*",end=" ")
        else:
            print(c,end=" ")
        c+=1
    print()
print()
for i in range(1,n*2):
    if i==n:
        for j in range(1,n):
            print("*",end=" ")
        print()
    else:
        for j in range(1,n):
            if j in(1,4):
                print("*",end=" ")
            else:
                print(" ",end=" ")
        print()
print()
for i in range(1,n*2):
    if i in(1,n):
        for j in range(1,n):
            print("*",end=" ")
        print()
    elif i in (2,3,4):
        for j in range(1,n):
            if j in (1,4):
                print("*",end=" ")
            else:
                print(" ",end=" ")
        print()
    else:
        for j in range(1,n):
            if j in (1,4):
                print("*",end=" ")
            else:
                print(" ",end=" ")
        print()
print()
for i in range(1,n*2):
    if i in(1,n):
        for j in range(1,n):
            print("*",end=" ")
        print()
    elif i in (2,3,4):
        for j in range(1,n):
            if j in (1,4):
                print("*",end=" ")
            else:
                print(" ",end=" ")
        print()
    else:
        if i>n:
            for j in range(1,2):
                print("*",end=" ")
            print()


