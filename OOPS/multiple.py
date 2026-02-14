class father:
    def __init__(self,fname,fage,flocation):
        self.fname=fname
        self.fage=fage
        self.flocation=flocation
    def fatherdetail(self):
        print(f'father name={self.fname} and is age={self.fage} and he is from {self.flocation}')
        print()

class mother:
    def __init__(self,mname,mage,mlocation):
        self.mname=mname
        self.mage=mage
        self.mlocation=mlocation
    def motherdetail(self):
        print(f'mother name={self.mname} and is age={self.mage} and he is from {self.mlocation}')
        print()

class child(father,mother):
    def __init__(self,fname,fage,flocation,mname,mage,mlocation,cname,cage,clocation):
        father.__init__(self,fname,fage,flocation)
        mother.__init__(self,mname,mage,mlocation)
        self.cname=cname
        self.cage=cage
        self.clocation=clocation
    def childdetails(self):
        print(f'child name={self.cname} and is age={self.cage} and he is from {self.clocation}')
        print()
        print(f'father name={self.fname} and is age={self.fage} and he is from {self.flocation}')
        print(f'mother name={self.mname} and is age={self.mage} and he is from {self.mlocation}')

c=child("viki",20,"tambaram","vibu",21,"perugalathur","karthik",15,"chennai")
c.fatherdetail()
c.motherdetail()
c.childdetails()