import random

class Die:
    def __init__(self, sides=6):
        self.sides = sides
    
    def roll_dice(self):
            print(random.randint(1, self.sides))

dadu6 = Die()
dadu10 = Die(10)
dadu20 = Die(20)

dadu6.roll_dice()
dadu10.roll_dice()
dadu20.roll_dice()
