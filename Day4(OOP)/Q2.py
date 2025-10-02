"""
Q2-1. Country
Write class `Country`.

- Using the `__init__` method, make a class `Country` that takes name, population, and area as parameters.
- Define an `is_larger` method that returns `True` only when the first country has a larger area than the second country (Return `False` if the area is the same).
- Define a `population_density` method that returns the population density (number of people per area) of a country (There is no case where the area is zero).
"""

class Country:
    def __init__(self, name, population, area):
        # Write your code
        pass

    def is_larger(self, compare):
        # Write your code
        pass
        
    def population_density(self):
        # Write your code
        pass
    
"""
Q2-2. Continent
Write class `Continent`.

- By using `__init__` method, make class `Continent` that takes name, countries as parameters.  Countries is a list of `Country` objects and at least has more than one element.
- Define `total_population` method that returns the sum of the population of countries belonging to the continent
"""

class Continent:
    def __init__(self, name, countries):
        # Write your code
        pass

        
    def total_population(self):
        # Write your code
        pass