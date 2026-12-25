from abc import ABC,abstractmethod

#abc :abstract base class
class Base(ABC):

    @abstractmethod                             #Abstract
    def addition(self,No1,No2):
        pass

class Derived(Base):
    def addition(self,No1,No2):                 #Concrete
        return No1 + No2


dobj = Derived()            
ret = dobj.addition(10,11)
print("Addition is : ",ret)