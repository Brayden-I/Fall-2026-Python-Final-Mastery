# imports

# functions
import random


def split_loot(total, heroes):
    """Split gold evenly among heroes, rounding up.

    >>> split_gold(100, 3)
    34
    >>> split_gold(90, 3)
    30
    """
    
    return -(-total // heroes)  # Ceiling division (//)

def bonus_gold():
    """Split gold evenly among heroes, rounding up.

    Args:
        total: Amount of gold to split.
        heroes: Number of heroes sharing it.

    Returns:
        The gold each hero receives, rounded up.

    Raises:
        ZeroDivisionError: If heroes is 0.
    """
    
    return random.choice([10, 20, 30, 40, 50, 60])