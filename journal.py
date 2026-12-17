#imports
import os

# Constants
JOURNAL_FILE = os.path.join(os.getcwd(), "journal.txt")

# Functions
# SKILL 1.1
# Files being opened in 'a' mode means it has io access is to add to existing data. This is called appending and it adds after existing data.
def add_entry(path, place, gold):
    try:
        with open(path, 'a') as f:
            f.write(f"{place},{gold}\n") # Here we write data but it occurs after the existing data
    except ValueError:
        print("Invalid gold value. Please enter a number.")
        return

# SKILL 1.1
# Files being opened in 'r' mode means it has io access to read data. No writing is done
def read_entries(path):
    try:
        res = []
        
        with open(path, 'r') as f:
            data = f.readlines() # We read all the lines here and it returns them as a string list
            
            if not data:
                return []
            
            for line in data:
                line_split = line.split(',') # We split that list to parse the second value as an int below
                
                res.append((line_split[0], int(line_split[1]))) # We append the new tuple item to the end
    
            return res
    except FileNotFoundError:
        return []

def total_gold(path):
    try:
        entries = read_entries(path) # We call the read_entries function from above
        total = 0
        for _, gold in entries: # This for loop iterates through the entries and uses it's second value, gold, to sum it
            total += int(gold)
        return total
    except ValueError:
        print("Invalid gold value in journal.")
        return 0
    except FileNotFoundError:
        return 0
# Main
# Menu loop for journal entries

while True:
    print("Journal Menu:")
    print("1) Add entry")
    print("2) View entries")
    print("3) Quit")
    print()
    entry = input("Choice: ").lower()
    if entry == '1':
        place = input("Place: ")
        gold = input("Gold found: ")
        if gold.isdigit():
            gold = int(gold)
        else:
            print("Gold must be a whole number.")
            continue
        
        add_entry(JOURNAL_FILE, place, gold)
    elif entry == '2':
        entries = read_entries(JOURNAL_FILE)
        for place, gold in entries:
            print(f"{place}: {gold}")
    elif entry == '3':
        break
    else:
        print("Invalid choice. Please try again.")
    print()