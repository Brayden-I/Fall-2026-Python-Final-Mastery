#imports
import os

# Constants
DB_FILE = os.path.join(os.getcwd(), "test_guild.db")

# Functions
def create_table(path):
    import sqlite3
    conn = sqlite3.connect(path)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS heroes
                 (name TEXT PRIMARY KEY, role TEXT, level INTEGER)''')
    conn.commit()
    conn.close()
    
def add_hero(path, name, role, level):
    import sqlite3
    conn = sqlite3.connect(path)
    c = conn.cursor()
    c.execute("INSERT INTO heroes (name, role, level) VALUES (?, ?, ?)", (name, role, level))
    conn.commit()
    conn.close()
    
def heroes_by_level(path):
    import sqlite3
    conn = sqlite3.connect(path)
    c = conn.cursor()
    c.execute("SELECT name, role, level FROM heroes ORDER BY level DESC")
    result = c.fetchall()
    conn.close()
    return result

def heroes_in_role(path, role):
    import sqlite3
    conn = sqlite3.connect(path)
    c = conn.cursor()
    c.execute("SELECT name, level FROM heroes WHERE role = ? ORDER BY level DESC", (role,))
    result = c.fetchall()
    conn.close()
    return result

def average_level(path):
    import sqlite3
    conn = sqlite3.connect(path)
    c = conn.cursor()
    c.execute("SELECT AVG(level) FROM heroes")
    result = c.fetchone()[0]
    conn.close()
    return result if result is not None else 0

def count_by_role(path):
    import sqlite3
    conn = sqlite3.connect(path)
    c = conn.cursor()
    c.execute("SELECT role, COUNT(*) FROM heroes GROUP BY role")
    result = dict(c.fetchall())
    conn.close()
    return result

def level_up(path, name):
    import sqlite3
    conn = sqlite3.connect(path)
    c = conn.cursor()
    c.execute("UPDATE heroes SET level = level + 1 WHERE name = ?", (name,))
    conn.commit()
    conn.close()
    
def retire(path, name):
    import sqlite3
    conn = sqlite3.connect(path)
    c = conn.cursor()
    c.execute("DELETE FROM heroes WHERE name = ?", (name,))
    conn.commit()
    conn.close()

def print_roster(path):
    for name, role, level in heroes_by_level(path):
        print(f"  {name} the {role}, level {level}")


def main(db_path="guild.db"):
    create_table(db_path)
    add_hero(db_path, "Brenna", "Warrior", 3)
    add_hero(db_path, "Corwin", "Mage", 5)
    add_hero(db_path, "Dax", "Rogue", 2)
    add_hero(db_path, "Elsbeth", "Mage", 4)

    print("By level:")
    print_roster(db_path)
    print(f"Mages: {heroes_in_role(db_path, 'Mage')}")
    print(f"Average level: {average_level(db_path)}")
    print(f"Heroes per role: {count_by_role(db_path)}")

    level_up(db_path, "Dax")
    retire(db_path, "Brenna")

    print("After a level-up and a retirement:")
    print_roster(db_path)


if __name__ == "__main__":
    main()