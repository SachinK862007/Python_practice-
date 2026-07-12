# Multiple inheritance and multilevel inheritance 
class Animal:
    def __init__(self, name):
        self.name = name 
    def eat(self):
        print(f' {self.name} is eating')

    def sleep(self):
        print(f' {self.name} is sleeping')


class Pray(Animal):                 #parent class is inherited by an other parent class called Animal
    def flee(self):
        print(f" {self.name} if fleeing")

class Predator(Animal):
    def hunt(self):
        print(f" {self.name} is hunting")


class Rabbit(Pray):                     # it has inherited form the parent class called Pray (which is inherited form Animal class and has both features) 
    pass

class Hawk(Predator):
    pass

class Fish(Pray, Predator):         #inherits multiple class
    pass

#rabbit = Rabbit()   #this is to create a n object in a varible and then call the function using that variable
#hawk = Hawk()       # boject is Rabbit() inside a variable 
#fish = Fish()
#
#rabbit.flee()       #this function is called using the variable name and the function name
#hawk.hunt()
#fish.flee()
#fish.hunt()

Rabbit("Budy").flee()                 # this command is used to call the function directly without a variable name and the function name
Hawk("Tiny").hunt()                   # object is Rabbit() and function call is flee() without storing inside a variable 
Fish("Nemo").flee()
Fish("nemo").hunt()

print()

Rabbit("Budy").eat()
Rabbit("Budy").sleep()