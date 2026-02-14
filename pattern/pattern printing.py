n=5

print("1.")
for i in range(1,n+1):
    for j in range(1,n+1):
        print("*",end=" ")
    print()
print()

print("2.")
for i in range(1,n+1):
    for j in range(1,n+1):
        print(i,end=" ")
    print()
print()
print("3.")

for i in range(1,n+1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()
print()

print("4.")
sum=1
for i in range(1,n+1):
    for j in range(1,i+1):
        print(sum,end=" ")
        sum+=1
    print()
print()
print("5.")
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()
print()
print("6.")
for i in range(1,n+1):
    printvalue=0 if i%2==0 else 1
    for j in range(1,i+1):
        print(printvalue,end=" ")
        printvalue=1 if printvalue==0 else 0
    print()
print()
print("7.")
for i in range(n,0,-1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()
print()
print("7.(A)")
for i in range(1,n+1):
    for j in range(n-(i-1)):
        print("*",end=" ")
    print()
print()
print("7.(B)")
for i in range(1,n+1):
    for j in range(n+1-i):
        print("*",end=" ")
    print()
print()
print("8.")
for i in range(1,n+1):
    for j in range(n-(i-1)):
        print(i,end=" ")
    print()
print()
print("9.")
for i in range(n,0,-1):
    for j in range(i):
        print(i,end=" ")
    print()
print()
print("10.")
for i in range(1,n+1):
    for j in range(n-(i-1)):
        print(j+1,end=" ")
    print()
print()
print("11.")
for i in range(1,n+1):
    for j in range(n,0,-1):
        row="*" if j<=i else " "
        print(row,end=" ")
    print()
print()
print("11.(B)")
for i in range(1,n+1):
    for j in range(1,n+1-i):
        print(" ",end=" ")
    for k in range(1,i+1):
        print("*",end=" ")
    print()
print()
print("12.")
for i in range(n):
    for j in range(i):
        print(" ",end=" ")
    for k in range(n-i):
        print("*",end=" ")
    print()
print()
print("13")
for i in range(1,(n*2)):
    row=(n*2)-i if i>n else i
    for j in range(row):
        print("*",end=" ")
    print()
print()
print("14.")
for row in range(1,n+1):
    for space in range(n-row):
        print(" ",end=" ")
    for star in range((row*2)-1):
        print("*",end=" ")
    print()
print()
print("15.")
for i in range(n, 0, -1):
    for j in range(n - i):
        print(" ", end=" ")
    for k in range(1, i * 2):
        print("*", end=" ")
    print()
print()
print("16.")
for i in range(1,n*2):
    space=n-i if i<=n else i-n
    star=(i*2)-1 if i<=n else (((n*2)-i)*2)-1
    for j in range(space):
        print(" ",end=" ")
    for k in range(star):
        print("*",end=" ")
    print()
print()
print("17.")
for i in range(1, (n * 2) + 1):
    space = i - 1 if i <= n else (n * 2) - i
    star = n + 1 - i if i <= n else i - n
    for j in range(space):
        print(" ", end="")
    for k in range(star):
        print("*", end=" ")
    print()
print()
print("18.")
for i in range(1,n*2):
    space=i-1 if i<=n else ((n*2)-i)-1
    star=n+1-i if i<=n else (i+1)-n
    for j in range(space):
        print(" ",end="")
    for k in range(star):
        print("*",end=" ")
    print()
print()
print("19.")
for i in range(1,n+1):
    for j in range(1,n-i+1):
        print(" ",end=" ")
    for k in range(1,(i*2)-1+1):
        star="*" if k==1 or k==(i*2)-1 or i==n else " "
        print(star,end=" ")
    print()
print()
print("20.")
for i in range(1,(n*2)+1):
    row=(n*2)-i+1 if i>n else i
    for j in range(1,(n*2)+1):
        if(j<=n-(row-1)) or j>n+(row-1):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
print()
print("21.")
for i in range(1,n+1):
    for j in range(i-1):
        print(" ",end=" ")
    for k in range(1,(n*2)-(i*2)+2):
        star="*" if i==1 or k==1 or k==(n*2)-(i*2)+1 else " "
        print(star,end=" ")
    print()
print()
print("22.")
for row in range(1, n*2):
    for col in range(1, n*2):
        minDist = min(row, col,2 * n - row, 2 * n - col)
        print((minDist), end=" ")
    print()
print()
print("23.")
