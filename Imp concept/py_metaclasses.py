# Practicing the concept of metaclasses in python 
# Basicly it creates the roals for the class and objects 

# before knowing metaclasses
class test:
    pass

print(type(test))

print()
Test = type('Test', (), {"x": 5})   # 'Test' is the internal representation  of the class 
                                    # '()' anything that we inhereted from other class
                                    # '{}' it takes the attrabutes like {'x': 5}
t = Test()
print(Test)     # prints the class and its name like "<class '__main__.Test'>"
print()
print(t)        # this gives the output like "<__main__.Test object at 0x0000023CD634C590>"
print(t.x)      # this prints the value of the attrabue from the class
t.wy = "hello"     # defining the attrabute outside the class 
print(t.wy)
class Foo:
    def show(self):
        print("HI !")

def add(self):
    self.z = 9
Test = type('Test', (Foo,), {'x': 5, "add": add})   # comma is nessary in '()' to consider it as a touple 
t = Test()
t.wy = "hello"
print(t.wy)
t.add()

print(t.z)  #prints "9"

t.show()

# going to meta classes

class Meta(type):
    def __new__(self, class_name, bases, attrabute):
        print(attrabute)

        a = {}
        for name, val in attrabute.items():
            if name.startswith("__"):
                a[name] = val
            
            else:
                a[name.upper()] = val
        
        #print(a)

        return type(class_name, bases, a)

class Dog(metaclass = Meta):
    x = 5
    y = 8

    def hello(self):
        print("Hello")

d = Dog()
#print(d.x)  #shows error because in the meta class all the thins are modefied to capetalized and it cannot be acissed 
print(d.X)  #shows the value of the x 
#print(d.hello())    # shows the error cannot be acissed 
print(d.HELLO())    # prints the output 