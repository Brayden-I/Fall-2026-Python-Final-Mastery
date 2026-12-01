#imports
import os

# Constants
JOURNAL_FILE = os.path.join(os.getcwd(), "journal.txt")

# Functions
def add_entry(path, place, gold):
    try:
        with open(path, 'a') as f:
            f.write(f"{place},{gold}\n")
    except ValueError:
        print("Invalid gold value. Please enter a number.")
        return
    
def read_entries(path):
    try:
        res = []
        
        with open(path, 'r') as f:
            data = f.readlines()
            
            if not data:
                return []
            
            for line in data:
                line_split = line.split(',')
                
                res.append((line_split[0], int(line_split[1])))
    
            return res
    except FileNotFoundError:
        return []
    if not os.path.exists(path):
        return []
    with open(path, 'r') as f:
        return f.readlines()

def total_gold(path):
    try:
        entries = read_entries(path)
        total = 0
        for _, gold in entries:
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