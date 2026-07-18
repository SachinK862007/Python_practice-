#@property decorator

class Rectangle:
    def __init__(self, width, height):
        self._width = width
        self._height = height

    @property                   #getter method to read 
    def width(self):
        return f"{self._width}cm"

    @property
    def height(self):
        return f"{self._height}cm"

    @width.setter               #setter method to write 
    def width(self, new_width):
        if new_width > 0:
            self._width = new_width
        else:
            print("Width must be grater than zero")

    
    @height.setter
    def height(self, new_height):
        if new_height > 0:
            self._height = new_height
        else:
            print("Height must be grater than zero")

    @width.deleter          #deleter method to delet
    def width(self):
        del self._width
        print("Width has been deleted")

    @height.deleter
    def height(self):
        del self._height
        print("Height has been deleted")

rectangle = Rectangle(3, 4)

rectangle.width = 5

del rectangle.width
del rectangle.height

#print(rectangle.width)
#print(rectangle.height)