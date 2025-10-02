"""
Q4. Special Methods with Points
Python class can have special methods like  `__init__`.  Using the `Point` class from Q1 implement the following special methods.

- print() function on a point prints the (x,y) coordinates.  (Tip: use `__str__` )
    - e.g. ```P1 = Point(3,4); print(P1)```
    >```(3,4)```
- Two `Point` objects can be added, subtracted, multiplied and divided with +, -, *, / .  Each case returns a `Point` object equal to the result of adding, subtracting, multiplying or dividing X,Y values individually.  (Tip: use `__add__`, `__sub__`, `__mul__`, `__truediv__`)
    - e.g. ```P1 = P1 + P1; print(P1)```
    >```(6,8)```
- Negative sign - in front of `Point` object returns `Point` object with reversed X, Y signs. (Tip: use `__neg__`)
    - e.g. ```P1 = -P1; print(P1)```
    >```(-6,-8)```
- Two `Point` objects can be compared using >, < returning boolean value.  One `Point` is greater than the other only when both X, Y values are greater.  (Tip: use `__gt__`, `__lt__`)
    - e.g. ```P2 = (1,2); print(P2 > P1)```
    >```True```
- You can call `Point` object.  This will return the sum of X, Y values.  (Tip: use `__call__`)
    - e.g. ```P1()```
    >```-14```
"""

class Point():
    def __init__(self, x, y):
        self.X = x
        self.Y = y

    def __str__(self):
        # Write your code
        pass
    
    def __add__(self, other):
        # Write your code
        pass
    
    def __sub__(self, other):
        # Write your code
        pass
    
    def __mul__(self, other):
        # Write your code
        pass
    
    def __truediv__(self, other):
        # Write your code
        pass
    
    def __neg__(self):
        # Write your code
        pass
    
    def __gt__(self, other):
        # Write your code
        pass

    def __lt__(self, other):
        # Write your code
        pass

    def __call__(self):
        # Write your code
        pass