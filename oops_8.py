#Duck typing "Another type of polymorphism"
# object must have minimum necessary attribues/methods
#if it looks like a duck and quacks like duck, it must be a duck

class Animal:
    alive = True

class Dog(Animal):
    def speak(self):
        print("WOOF!")

class Cow(Animal):
    def speak(self):
        print("MOOOO!")

class car:
# insted of honk we write speak for the minmum requiement  for the for loop to execute and car has nothing to do with animals
    #def honk(self):   # will show u thw error because a care a diffrent class and not animal 
    
    alive = False

    def speak(self):    
        print('HONK!')


animals = [Dog(), Cow(), car()]

for a in animals:
    a.speak()
    print(a.alive)
