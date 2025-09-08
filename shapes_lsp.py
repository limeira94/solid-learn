"""
In this code, you've defined Square as a subclass of Rectangle. As a user
might expect, the class constructor takes only the side of the square as an argument.
Internally, the .__init__ method initializes the parent's attributes, .width and
.height, with the side argument.

You've also defined a special method, .__setattr__(), to hook into Python's
attribute-setting mechanism and intercept the assignment of a new value to
either .width or .height attribute. Specifically, when you set one of those attributes,
the other attribute is also set to the same value.

Now you've ensured that the Square object always remains a valid square, making
your life easier for the small price of a bit of wasted memory. Unfortunately, this 
violates the Liskov Substitution Principle (LSP) because you can't replace instances
of Rectangle with their Square counterparts.

When someone expects a rectangle object in their code, they might assume that it'll
behave like one by exposing two independent .width and .height attributes.
Meanwhile, your Square class breaks that assumption by changing the behavior promised
by the object's interface. That could have surprising and unwanted consequences,
which would likely be hard to debug.

"""
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height
    
    
class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)
    
    def __setattr__(self, key, value):
        super().__setattr__(key, value)
        if key in ("width", "height"):
            self.__dict__["width"] = value
            self.__dict__["height"] = value
            
# def redimensionar_para_cartao_postal(rect: Rectangle):
#     print(f"Redimensionando o objeto...")
#     rect.width = 15
#     rect.height = 10
    
#     area_esperada = 10 * 15
#     print(f"Dimensoes finais: {rect.width} x {rect.height}")
#     print(f"Area esperada: {area_esperada}, Area obtida: {rect.area()}")
    
#     assert rect.width == 15 and rect.height == 10
#     print("Redimensionamento bem-sucedido!")
    
# # --- Testando o código ---

# # 1. Usando a classe mãe Rectangle
# ret = Rectangle(5, 10)
# print("Testando com Rectangle:")
# redimensionar_para_cartao_postal(ret)

# # 2. Usando a classe filha Square
# sq = Square(5)
# print("\nTestando com Square:")
# try:
#     redimensionar_para_cartao_postal(sq)
# except AssertionError:
#     print("Falha no redimensionamento do Square!")
    
    
    
from abc import ABC, abstractmethod


"""
Shape becomes the type that you can substitute through polymorphism with either
Rectangle or Square, which are now siblings rather than a parent and a child. Notice
that both concrete shape types have distinct sets of attributes, different initializer
methods, and could potentially implement even more separate behaviors. The only
thing that they have in common is the ability to calculate their area.
"""
class Shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass

class Rectangle(Shape):       
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def calculate_area(self):
        return self.width * self.height
    
class Square(Shape):
    def __init__(self, side):
        self.side = side

    def calculate_area(self):
        return self.side ** 2