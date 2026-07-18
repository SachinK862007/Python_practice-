# Aggrigation type one (has things)
"""
#Aggregation "Represents a relationship where one object (the whole)"
#contains references to one or more independent object (the parts)

class Library:
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def list_books(self):
        return [f"{book.title} by {book.author}" for book in self.books]

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

library = Library("New York Public Library")

book1 = Book("Harry Potter", "J.K. Rowling")
book2 = Book("The Hobbit", "R.R. Tolkein")
book3 = Book("The colour of magic", "Terry Pratchet")

library.add_book(book1)
library.add_book(book2)
library.add_book(book3)

print(library.name)

for b in library.list_books():
    print(b) 
"""

# composition (owns things)

class Engine:
    def __init__(self, horse_power):
        self.horse_power = horse_power

class Wheel:
    def __init__(self, size):
        self.size = size

class Car:
    def __init__(self, make, model, horse_power, wheel_size):
        self.make = make
        self.model = model
        self.engine = Engine(horse_power)
        self.wheels = [Wheel(wheel_size) for wheel in range(4)]

    def display_car(self):
        r = (f"{self.make} {self.model} {self.engine.horse_power} hp {self.wheels[0].size} in ")
        return r

car1 = Car(make = "Ford", model = "Mustang", horse_power = 500, wheel_size = 18)
car2 = Car(make = "chervolet", model = "corvette", horse_power = 450, wheel_size = 20) 

print(car1.display_car())

print(car2.display_car())
