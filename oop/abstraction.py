from abc import ABC , abstractmethod

class Model(ABC):
    @abstractmethod
    def forward(self ,x): ...
    @abstractmethod
    def parameters(self): ...


class Linear(Model):
    def __init__(self ,w , b):
        self.w , self.b= w,b
    def forward(self,x):
        return self.w * x + self.b   
    def parameters(self):
        return {"w":self.w , "b":self.b}

m = Linear(2.0 ,1.0)
print(m.forward(3))
print(m.parameters)
