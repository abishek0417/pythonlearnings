class grandfather:
    def __init__(self,gname,gage,glocation):
        self.gname=gname
        self.gage=gage
        self.glocation=glocation
    def grandfatherdetail(self):
        print(f'grandfather name={self.gname} and is age={self.gage} and he is from {self.glocation}')



class father(grandfather):
    def __init__(self,gname,gage,glocation,fname,fage,flocation):
        grandfather.__init__(self,gname,gage,glocation)
        self.fname=fname
        self.fage=fage
        self.flocation=flocation
    def fatherdetail(self):
        print(f'father name={self.fname} and is age={self.fage} and he is from {self.flocation}')

class child(father):
    def __init__(self,gname,gage,glocation,fname,fage,flocation,sname,sage,slocation):
        father.__init__(self,gname,gage,glocation,fname,fage,flocation)
        self.sname=sname
        self.sage=sage
        self.slocation=slocation
    def childdetail(self):
        print(f'child name={self.sname} and is age={self.sage} and he is from {self.slocation}')
o=child('surya',60,'tambaram','vijay',30,'anna nagar','ajith',20,'poteri')
o.grandfatherdetail()
o.fatherdetail()
o.childdetail()

