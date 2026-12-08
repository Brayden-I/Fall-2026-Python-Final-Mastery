# imports
import random

# functions
def roll(sides):
    return random.randint(1, sides)

def roll_many(count, sides):
    return [roll(sides) for _ in range(count)] # returns a list of rolls