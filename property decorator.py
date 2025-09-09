class Rectangle:
    def __init__(self, width, height):
        self._width = width
        self._height = height

    @property
    def width(self):
        return f"{self._width: .1f}cm"


    @property
    def height(self):
        return f"{self._height: .1f}cm"

    @width.setter
    def width(self, new_value):
        if new_value > 0:
            self._width = new_value
        else:
            print("width must be greater than 0")

    @height.setter
    def height(self, new_value):
        if new_value > 0:
            self._height = new_value
        else:
            print("height must be greater than 0")

    @width.deleter
    def width(self):
        del self._width
        print("Width has been deleted")

    @height.deleter
    def height(self):
        del self._height
        print("Height has been deleted")


rectangle1 = Rectangle(100, 100)

rectangle1.width = 5
rectangle1.height = 8

del rectangle1.width
del rectangle1.height

# print(rectangle1.width,
#       rectangle1.height )