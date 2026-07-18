#Abstract class "A class that cannot be instantiated on its own; means to be subclassed"
#in abstract class u have to re write the def part again the child node and cannot create a object and if the child node does not have all the atrabutes of 
#parent class"Vehicle" it will show the typeerror that it dont have all the feature of the Vehicle class*

from abc import ABC, abstractmethod 
class Vehicale(ABC):
    
    @abstractmethod     # this are decorative comand 
    def go(self):
        pass

    @abstractmethod
    def stop(self):
        pass

class Car(Vehicale):
    def go(self):
        print('U drive the car')

    def stop(self):
        print('U stop the car')

car = Car()
car.go()
car.stop()