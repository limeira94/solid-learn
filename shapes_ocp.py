from math import pi


"""
Imagine that you need to add a new shape, maybe a square. How would you do that?
Well, the option here is to add another elif clause to __init__ and to .calculate_area.
Having to make these changes to create new shapes means that your class is open to
modification.
That violates the open-closed principle (OCP).
How can you fix your class to make it open to extension buyt closed to modification?
"""
class Shape:
    def __init__(self, shape_type, **kwargs):
        self.shape_type = shape_type
        if shape_type == "rectangle":
            self.width = kwargs["width"]
            self.height = kwargs["height"]
        elif shape_type == "circle":
            self.radius = kwargs["radius"]
        
    def calculate_area(self):
        if self.shape_type == "rectangle":
            return self.width * self.height
        elif self.shape_type == "circle":
            return pi * self.radius ** 2


"""
In this code, you completely refactored the Shape class, turning it into an abstract
base class (ABC). This class provides the required interface (API) for any shape that
you'd like to define.
That interface consist of a .shape_type attribute and a .calculate_area method that
you must override in all the subclasses.
This update closes the class to modifications. Now you can add new shapes by simply
class design without the need to modify Shape. In every case, you'll have to implement
the required interface. which also makes your classes polymorphic.
"""

from abc import ABC, abstractmethod
from math import pi

class Shape(ABC):
    def __init__(self, shape_type):
        self.shape_type = shape_type
    
    @abstractmethod
    def calculate_area(self):
        pass
    
class Circle(Shape):
    def __init__(self, radius):
        super().__init__("circle")
        self.radius = radius

    def calculate_area(self):
        return pi * self.radius ** 2

class Rectangle(Shape):
    def __init__(self, width, height):
        super().__init__("rectangle")
        self.width = width
        self.height = height

    def calculate_area(self):
        return self.width * self.height

class Square(Shape):
    def __init__(self, side):
        super().__init__("square")
        self.side = side

    def calculate_area(self):
        return self.side ** 2