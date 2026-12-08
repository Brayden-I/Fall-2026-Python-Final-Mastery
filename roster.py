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