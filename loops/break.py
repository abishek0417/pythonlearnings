l=[2,6,3,0,22,34,13]
for i in range(len(l)):
    if l[i]==22:
        break
    else:
        print(l[i],end=" ")
print()
for i in range(len(l)):
    if l[i]==22:
        continue
    else:
        print(l[i],end=" ")

txt="str hi welcome"
for i in txt:
    if i in ("a","e","i","o","u"):
        break
    else:
        print(i)