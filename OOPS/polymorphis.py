#inbuild polymorphism
a=5
b=8
print(a+b)
a='hello'
b='world'
print(a+b)
#function overloading
def sumofnum(*args):
    sum=0
    for a in args:
        sum+=a
    return sum
b=sumofnum(1,7,9,10)
c=sumofnum(21,22,23,24,25,26,27,28,29,30)
print(b)
print(c)

#overiding
class animal:
    def speak(self):
        return "animal speak"
class dog(animal):
    def speak(self):
        return "dog is barking"
class cat(animal):
    def speak(self):
        return "cat is meow"
o1=dog()
o2=cat()
o3=animal()
result3=o3.speak()
result1=o1.speak()
result2=o2.speak()
print(result1)
print(result2)
print(result3)
#_________class with polymorphism

class india:
    def population(self):
        print("104million")
    def typeofcountry(self):
        print("developing")
    def geograpihacial(self):
        print("asia continent")
class russia:
    def population(self):
        print("80million")
    def typeofcountry(self):
        print("developed")
    def geograpihacial(self):
        print("asia continent")
class america:
    def population(self):
        print("60million")
    def typeofcountry(self):
        print("developed")
    def geograpihacial(self):
        print("europian continent")

i=india()
r=russia()
a=america()

for o in (i,r,a):
    o.population()
    o.typeofcountry()
    o.geograpihacial()
    print("------------")

#-----------inheritance with polymorphism
class shape:
    def volume(self):
        pass
class square(shape):
    def __init__(self,a):
        self.a=a
    def volume(self):
        print(f"volume={self.a**2}")
class rectangle(shape):
    def __init__(self,l,b):
        self.l=l
        self.b=b
    def volume(self):
        print(f"volume={self.l*self.b}")
class circle(shape):
    def __init__(self,r):
        self.r=r
    def volume(self):
        print(f"volume={(3.14)*(self.r**2)}")
'''s=square(6)
r=rectangle(7,9)
c=circle(4)'''
shap=[square(6),rectangle(7,9),circle(4)] #we us in this way because it is inheritade shap is object for all three
for o in shap:
    o.volume()
    print("------------")
