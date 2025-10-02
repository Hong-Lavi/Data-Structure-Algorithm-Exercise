# Do Not modify
class Adventurer:
    def __init__(self, name, job, level=1):
        self.name = name
        self.job = job
        self.level = level

    def levelup(self):
        self.level += 1

class Warrior(Adventurer):
    def __init__(self, name, level=1):
        super().__init__(name, "Warrior", level)
        self.strength = 15

    def levelup(self):
        super().levelup()
        self.strength += 3
        if self.level>= 200:
            self.job="Sword Master"


# Write your code here

