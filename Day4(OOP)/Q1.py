"""
Q1. Cartesian Plane
Write two classes `Point` and `Line`.
- `Line` has `slope` method that returns the slope of the line
- `Line` has `length` method that returns the length of the line

"""


import math

class Point():
    def __init__(self, x: float, y: float)-> None:
        self.x=x
        self.y=y


    # Write your cod


class Line:
    def __init__(self, p1: Point, p2: Point)-> None:
        self.p1=p1
        self.p2=p2

    def slope(self):
        if self.p2.x==self.p1.x:
            return math.inf
        else:
            s=(self.p2.y-self.p1.y)/(self.p2.x-self.p1.x)
            return s

    def length(self):
        l=math.sqrt((self.p2.y-self.p1.y)**2+(self.p2.x-self.p1.x)**2)
        return l

p1=Point(0, 0)
p2=Point(3, 4)

a=Line(p1, p2)
print(a.slope())
print(a.length())
    # Write your code

