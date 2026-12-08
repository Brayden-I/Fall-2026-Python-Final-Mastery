# imports

# functions
from random import random


def split_loot(total, heroes):
    return -(-total // len(heroes))  # Ceiling division (//)

def bonus_gold():
    return random.choice([10, 20, 30, 40, 50, 60])