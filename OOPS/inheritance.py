class father:
    def __init__(self,fname,fage,flocation):
        self.fname=fname
        self.fage=fage
        self.flocation=flocation
    def fatherdetail(self):
        print(f'father name={self.fname} and is age={self.fage} and he is from {self.flocation}')

class child(father):
    def __init__(self,fname,fage,flocation,sname,sage,slocation):
        father.__init__(self,fname,fage,flocation)
        self.sname=sname
        self.sage=sage
        self.slocation=slocation
    def childdetail(self):
        print(f'child name={self.sname} and is age={self.sage} and he is from {self.slocation}')
'''
o = father('vibu', 23, 'chennai')
c=child('viki',20,'anna nagar')
o.fatherdetail()
c.childdetail()'''

s=child('vibu', 23, 'chennai','viki',20,'anna nagar')
s.fatherdetail()
s.childdetail()


class A:
    def fun1(self):
        print("i am function 1")
class B(A):
    def fun2(self):
        print("i am function 2")
O=B()
O.fun1()
O.fun2()
