from abc import ABC,abstractmethod

#abc :abstract base class
class Base(ABC):

    @abstractmethod             #hiding implementation details to child class
    def addition(self,No1,No2):
        pass

class Derived(Base):
    pass

dobj = Derived()            #error

