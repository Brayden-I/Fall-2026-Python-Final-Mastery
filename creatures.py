class Creature:
    species = "creature"

    def __init__(self, name, health):
        self.name = name
        self.health = health

    def attack(self):
        return 1 # Default creature attack strength

    def describe(self):
        return f"{self.name} the {self.species} ({self.health} HP)"

    def take_damage(self, amount):
        self.health = max(0, self.health - amount)

    def is_alive(self):
        return self.health > 0

# create a goblin class that inherits Creature
class Goblin(Creature):
    species = "goblin"

    def __init__(self, name):
        super().__init__(name, 20)

    def attack(self):
        return 4

# Create a dragon that inherits Creature
class Dragon(Creature):
    species = "Dragon"

    def __init__(self, name):
        super().__init__(name, 100)
        self.breath = "fire"

    def attack(self):
        return 20

    def describe(self):
        return super().describe() + ", breathing fire"

# Create a slime that inherits Slime
class Slime(Creature):
    species = "Slime"

    def __init__(self, name):
        super().__init__(name, 8)

# Standalone function that inherits creatuire
def total_attack(creatures):
    result = 0
    for creature in creatures:
        attack = creature.attack()
        result += attack
        print(f"{creature.name}: {attack}")

    print("-----------")
    print(f"Total: {result}")

party = [Goblin("Snik"), Goblin("Gnarl"), Dragon("Smaug"), Slime("Slime")]
print(total_attack(party))   # 29
    