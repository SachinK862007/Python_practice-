# Inhertiance "alows a class to inhrit the attrabutes and methods form an other class takinf the example animal class"
#this process help to dreuce code complexity and increase readablity 

class Animal:               #Parent class
    def __init__(self, name):
        self.name = name
        self.alive = True
    
    def eat(self):
        print(f"{self.name} is eating")

    def sleep(self):
        print(f"{self.name} is sleeping")

class Dog(Animal):              #inherited class
    #pass    #does not show the error and code will be exicuted and it will "Pass"
    def speak(self):
        print('WOOF!')
class Cat(Animal):
    #pass
    def speak(self):
        print('WEOW!')

class Mouse(Animal):
    #pass
    def speak(self):
        print('SQUEEK!')

dog  = Dog('Scooby')
cat = Cat('bat')
mouse = Mouse('shine')

print(dog.name)
print(dog.alive)
dog.eat()
dog.sleep()
dog.speak()