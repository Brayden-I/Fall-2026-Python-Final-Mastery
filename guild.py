# imports
import sys
from datetime import data

from guildtools import roll_die, split_gold
from journal import total_gold
from roster import level_up

USAGE = "Usage: python guild.py roll SIDES | split TOTAL HEROES | today"

# imports
from datetime import data

from guildtools import roll_die, split_gold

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
        
    command = arg[0]

    if command == "roll" and len(args) == 2:
        sides = to_int(args[1])
        print(f"Rolled a d{sides}: {roll_die(sides)}")
        
    elif command == "split" and len(args) == 3:
        total = to_int(args[1])
        heroes = to_int(args[2])
        print(f"Each of {heroes} heroes gets {split_gold(total, heroes)} gold.")
        
    elif command == "today" and len(args) == 1:
        print(f"Today is {date.today().isoformat()}")
    
    else:
        usage_error()
        
if __name__ == "__main__":
    main()