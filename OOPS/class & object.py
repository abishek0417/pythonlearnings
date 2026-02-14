#oops
# class and object
# classmethod and static method
# inheritance - single,multiple,multilevel,hybrid,hierarical
# polymorphisim

# inherite syntax
# class classname.classname()

class class1:
    pass
class class2:
    print("hello")
    print("welcome")

class class3:
    a=5
    b="hello"
    def welcomeoops(self):
        return "helloworld"
    def printvalue(self):
        return self.a**2
o=class3()
print(o.a)
print(o.b)
result1=o.welcomeoops()
print(result1)
result2=o.printvalue()
print(result2)
print(class3.a) #we can able to access variable using class but cant able to access func using class like class3.welcomeoops()

#constructure
#whenever object is created it will run automatically
#__init__(self) -> non-parametrized constructor
#__init__(self,a,b) ->parametrized constructor

class class4:
    a='5'
    def __init__(self):
        print("-----------")
        print("i will run whenever object is called")
        print("-----------")
    def printa(self):
        return self.a*int(self.a) #string will work with + and * so string(5) will retrun int(5) times
p=class4()
print(p.a)
result3=p.printa()
print(result3)

class class5:
    def __init__(self,name,age,salary):
        self.name=name
        self.age=age
        self.salary=salary
    def printpersonaldetails(self):
        return f"""
        name={self.name}
        age={self.age}
        salary={self.salary}"""
o5=class5('anbu',22,25000)
result5=o5.printpersonaldetails()
print(result5)
o6=class5('viki',25,50000)
result6=o6.printpersonaldetails()
print(result6)
o5.salary=70000
result5=o5.printpersonaldetails()
print(result5)
'''
del o6.salary
result6=o6.printpersonaldetails()
print(result6)'''

