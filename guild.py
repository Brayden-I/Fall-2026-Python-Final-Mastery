# imports
import sys
from datetime import date

from guildtools import dice, loot

USAGE = "Usage: python guild.py roll SIDES | split TOTAL HEROES | today"

# functions
def usage_error():
    print(USAGE)
    sys.exit(1)

def to_int(text):
    try:
        return int(text)
    except ValueError:
        usage_error()
        
# MAIN

def main():
    args = sys.argv[1:]
    if not args:
        usage_error()
        
    command = args[0]

    if command == "roll" and len(args) == 2:
        sides = to_int(args[1])
        print(f"Rolled a d{sides}: {dice.roll(sides)}")
        
    elif command == "split" and len(args) == 3:
        total = to_int(args[1])
        heroes = to_int(args[2])
        print(f"Each of {heroes} heroes gets {loot.split_loot(total, heroes)} gold.")
        
    elif command == "today" and len(args) == 1:
        print(f"Today is {date.today().isoformat()}")
    
    else:
        usage_error()
        
if __name__ == "__main__":
    main()