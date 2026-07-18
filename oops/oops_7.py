# Polymorphism 

import module as m
from abc import ABC, abstractmethod

class shape:
    @abstractmethod
    def area(self):
        pass

class circle(shape):
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return m.pi * self.radius ** 2 

class square(shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2

class triangle(shape):
    def __init__(self, height, base):
        self.height = height
        self.base = base

    def area(self):
        return self.base * self.height * 0.5

class Pizza(circle):
    def __init__(self, topping, radius):
        super().__init__(radius)
        self.topping = topping


shapes = [circle(4), square(5), triangle(6, 7), Pizza("pepperoni", 15)]

for s in shapes:
    print(f"{s.area()} cm²")        #for cm^2 type alt+0178

"""
in this i am considering the shapes like circle, square, triangle but the pizza is a food and it has a shape 
this is where one name many form comes "polymorfhism"
"""