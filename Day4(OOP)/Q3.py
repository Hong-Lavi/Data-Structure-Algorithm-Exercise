    
"""
## Q3. Pokemon Inheritance
Write classes `Pikachu` and `Charmander` that inherit `Pokemon`

- Define `__init__` method so that both classes inherit from `Pokemon`.
- `Pikachu` and `Charmander` are of "ELECTIC" and "FLAME" types, respectively.
- `Pikachu` and `Charmander` have 100, 200 health, respectively.
- `Pikachu` and `Charmander` each have instance variables elecLV and flameLV of 10 and 5 respectively.
- Override `cry` method for `Pikachu` so that "Pika Pika!" is printed.
- Override `attack` method so that each pokemon decrease opponent's health by the amount of their elecLV or flameLV.
- `Pikachu` only deals half of the damage when attacking a "FLAME" type.
- `Charmander` deals double damage when attacking an "ELECTRIC" type.
"""

# Run without modification
class Pokemon:
    def __init__(self, name, type, hp):
        self.name = name
        self.type = type
        self.hp = hp
    
    def getName(self):
        return self.name
    
    def getHp(self):
        return self.hp
    
    def getType(self):
        return self.type
    
    def decreaseHp(self, amount):
        self.hp -= amount
    
    def cry(self):
        print(f'{self.getName()} cries')

    def attack(self, opponent):
        print(f'{self.name} attacks {opponent.getName()}!')


class Pikachu(Pokemon):
    def __init__(self):
        # Write your code
        pass
    
    def attack(self, opponent):
        ## Write your code
        pass
    
    def cry(self):
        # Write your code
        pass

class Charmander(Pokemon):
    def __init__(self):
       # Write your code
        pass
    
    def attack(self, opponent):
        # Write your code
        pass

