def helloworld():
    print("hello world")
helloworld()
def helloworld1():
    return "hello world welcome to func"
a=helloworld1()
print(a)
print(helloworld())
print()
def sumofindividual(n):
    sum=0
    for i in str(n):
        sum+=int(i)
    return sum
o=sumofindividual(891)
print(o)
print("2.count splited value")

def split(word):
    od=dict()
    for a in word:
        if a in od:
            od[a]+=1
        else:
            od[a]=1
        print(od)
    return od
s = "hello world"
result=split(s)
print(result)
print("3. login check")
def logincheck(username,password):
    if username=="admin":
        if password=="admin":
            return "success"
        else:
            return "incorrect password"
    elif username!="admin":
        return "incorrect username"
    else:
        if password!="admin":
            return "incorrect password"
        else:
            return "both are wrong"
result=logincheck("admin","admi")
print(result)