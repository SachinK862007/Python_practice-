#super() "Function used in a child class to call methods from a parent class (superclass)"
# Also you to extend the functionality of the inherited methids

import module as m

class Shape:    #super class
    def __init__(self, colour, filled):
        self.colour = colour
        self.filled = filled

    def describe(self):
        print(f"It is {self.colour} and {'filled' if self.filled else 'not filled'} \n")
    
class Circle(Shape):
    def __init__(self, colour, filled, radius):
        super().__init__(colour, filled)
        self.radius = radius

 # this is a method overwriting in which the function in parent and chils is given the same name "in this the child be displayed for 
 #the description"
    
    def describe(self):
         print(f"It is a circle of radius{m.pi * self.radius ** 2}cm^2 \n")
         #if u want the parent describe function we use super function 
         super().describe()



class Square(Shape):
    def __init__(self, colour, filled, width):
        super().__init__(colour, filled)
        self.width = width

    def describe(self):
        print(f"It is a square with an area of {self.width ** 2}cm^2 \n")
        #if u want the parent describe function we use super function 
        super().describe()


class Height(Shape):
    def __init__(self, colour, filled, height, width):
        super().__init__(colour, filled)
        self.height= height
        self.width = width

    def describe(self):
        print(f"It is a triangle of an area of {(self.height * self. width) / 2}cm^2 \n")
        #if u want the parent describe function we use super function 
        super().describe()

circle = Circle(colour = 'Red', filled = True, radius = 5)
square = Square(colour = 'Yellow', filled = True, width = 8)
triangle = Height(colour = 'Green', filled = False , height = 10, width = 5)

# circle
print(circle.colour)
print(circle.filled)
print(circle.radius)
print()
circle.describe()

#square
print(square.colour)
print(square.filled)
print(square.width)
square.describe()

#riangle
print(triangle.colour)
print(triangle.filled)
print(triangle.height)
triangle.describe()

""" 
In this super function the name of the argument in the super function can be changed 
make sure the function call will match the name changed 
dont worry if the name of the inheritd class match or not it will execute 
and the name of the argument must be same in the super class only 
this will reduce to find the name of the argument and change it manualy one by one 
it is only enough to change the name of the argument in the super class only and the code will run asusual 
"""