class Vector:
    def __init__(self,values):
        self.value = list(values)

    def __repr__(self):
        return f"Vector({self.value})"     
    def __str__(self):
        return f"<{', '.join(map(str, self.values))}>"


def __len__(self):  return len(self.values)
def __getitem__(self,i): return self.values[i]
def __setitem__(self, i, v): self.values[i] = v
def __iter__(self): return iter(self.values)
def __contains__(self,v): return v in self.values

def __add__(self, other):
        return Vector(a + b for a, b in zip(self.values, other.values))
def __mul__(self, scalar):
        return Vector(x * scalar for x in self.values)
def __rmul__(self, scalar):        
        return self * scalar


def __eq__(self, other):
        return isinstance(other, Vector) and self.values == other.values
def __hash__(self):
        return hash(tuple(self.values))
def __call__(self, scale=1):
        return Vector(x * scale for x in self.values)


v = Vector([1,2,3])
print(repr(v))         
print(str(v))        
print(len(v), v[0])  
print((v + Vector([4,5,6])).values)
print((3 * v).values)             
print(v(scale=10).values)  