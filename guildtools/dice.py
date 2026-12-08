# imports
import random

# functions
def roll(sides):
    """Roll a die with the given number of sides.

    Args:
        sides: Number of faces on the die. Must be at least 1.

    Returns:
        An integer from 1 to sides, inclusive.
    """
    return random.randint(1, sides)

def roll_many(count, sides):
    """Roll a die several times and return every result.

    Args:
        count: Number of times to roll the die.
        sides: Number of faces on the die. Must be at least 1.

    Returns:
        A list of count integers, each from 1 to sides, inclusive.
    """
    return [roll(sides) for _ in range(count)] # returns a list of rolls