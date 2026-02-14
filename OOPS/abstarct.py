from abc import abstractmethod,ABC
import math
class shape(ABC):
    @abstractmethod
    def volume(self):
        pass

class rectangle(shape):
    def __init__(self,len,bre):
        self.len=len
        self.bre=bre
    def volume(self):
        return f"volume of rectangle for given length={self.len} and breath={self.bre}={(self.len)*(self.bre)}"

class circle(shape):
    def __init__(self,radi):
        self.radi=radi
    def volume(self):
        return f"volume of the circle for given radius={(math.pi)*(self.radi**2)}"

class square(shape):
    def __init__(self,a):
        self.a=a
    def volume(self):
        return f"volume of the square for the given area={self.a**2}"

r=rectangle(4,7)
c=circle(5)
s=square(9)

for i in (r,c,s):
    o=i.volume()
    print(o)
    print()