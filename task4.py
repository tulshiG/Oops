# Task 4: Shape Calculator
# Level: Intermediate
# Concepts: Polymorphism, method overriding, method overloading patterns, operator overloading.
# Requirements
# 17. Create a Shape class with an area() method.
# 18. Create Circle, Rectangle and Triangle classes that override area().
# 19. Demonstrate polymorphism by calling area() on different shape objects.
# 20. Create a Calculator class whose add() method accepts two or more numbers using *args. (Python does not support
# traditional signature-based method overloading.)
# 21. Create a Vector class and overload the + operator using __add__().
class Shape:
    def area(self):
        return "area of shape"
class Circle(Shape):
    def area(self,radius):
        return (2*(22/7)*(radius**2))

class Rectangle(Shape):
    def area(self,length,breath):
        return (length*breath)

class Triangle(Shape):
    def area(self,base,height):
        return 0.5 *base *height

c = Circle()
r = Rectangle()
t = Triangle()

print("Circle Area:", c.area(2))
print("Rectangle Area:", r.area(5, 9))
print("Triangle Area:", t.area(5, 3))
class Calculator:
    def add(self, *args):
        return sum(args)
c=Calculator()
print("addition",c.add(10,20,30,40))
class Vector:
    def __init__(self,value):
        self.value=value
    def __add__(self,other):
        return self.value+ other.value
v1=Vector(10)
v2=Vector(4)
print(v1+v2)