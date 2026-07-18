# practicing the Descriptor concept


# 1 functions

class A:
    def f(self):
        pass
       
a = A()
print(a.f)

print(A.f)

class Function: 
    # othrt function stuff
    def __get__(self, obj, objtype = None):
        if obj is None:
            return self
        return     # other bound function 



# 2 propertyes 

class Rest:
    def __init__(self, w, h):
        self.width = w
        self.height = h

    @property
    def area(self):
        return self.width * self.height

def properties():
    print(Rest.__dict__['area'])
    rest = Rest(2, 4)
    print(rest.area)

p = properties()
print(p)

##  propper dis

class D:
    def __init__(self):
        print('__init__')

    #__set_name__
    #__set__
    #__delete__
    def __get__(self, inst, owner = None):  #this is a non data discriptor with only(get) if i add the set and delete in this it will be called as data discriptor
        print(f'__get__')
        return 5

class C:
    d = D()

    def __init__(self):
        self.__dict__['d'] = 9 #this will bypass the non data discriptors

print(C().d)


'''
it looks in the order like 
1. data discriptors
2.self.__dict__['d'] #dictonary
3.non-data descriptors
'''

# data discriptors 

class D:
    def __init__(self):
        print('__init__')

    def __set_name__(self, owner, name):
        # Prefixing with an underscore (e.g., '_d') avoids the infinite loop
        self.d_name = f"_{name}"

    def __set__(self, inst, val):
        print(f'got __set__ with {val}')
        # Corrected: setattr instead of setatter
        setattr(inst, self.d_name, val)

    def __delete__(self, inst):
        # Corrected: delattr instead of delatter
        delattr(inst, self.d_name)

    def __get__(self, inst, owner = None):
        print(f'__get__')
        if inst is None:
            return self
        # Corrected: getattr instead of getatter
        return getattr(inst, self.d_name, 5)

class C:
    d = D()

    def __init__(self):
        # We initialize the private variable '_d' to match the descriptor's storage name
        self._d = 9

c = C()
print(c.d)      # Outputs: __get__ \n 9
print(C().d)    # Outputs: __get__ \n 9

print()
# non data descriptor

class cashed:
    def __init__(self, fn):
        self.fn = fn
        self.name = fn.__name__

    def __set_name__(self, owner, name):
        self.name = name

    def __get__(self, inst, owner = None):
        if owner is None:
            return self

        ret = inst.__dict__[self.name] = self.fn(inst)
        return ret
class Q:
    @cashed
    def f(self):
        print('Computing f')
        return 9001

q = Q()
print(q.f)