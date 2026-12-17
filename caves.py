CAVE_MAP = {
    "name": "Entrance", "gold": 0, "tunnels": [
        {"name": "Mushroom Hall", "gold": 15, "tunnels": []},
        {"name": "Crystal Gallery", "gold": 40, "tunnels": [
            {"name": "Echo Chamber", "gold": 5, "tunnels": []},
            {"name": "Dragon's Den", "gold": 200, "tunnels": [
                {"name": "Hidden Vault", "gold": 500, "tunnels": []},
            ]},
        ]},
        {"name": "Flooded Pit", "gold": 0, "tunnels": []},
    ],
}


def count_rooms(cave):
    count = 1
    for room in cave["tunnels"]:
        count += count_rooms(room)
    return count


def total_gold(cave):
    total = cave["gold"]
    for room in cave["tunnels"]:
        total += total_gold(room)
    return total


def find_room(cave, name):
    if cave["name"] == name:
        return cave
    for room in cave["tunnels"]:
        found = find_room(room, name)
        if found is not None:
            return found
    return None


def depth(cave):
    deepest = 0
    for room in cave["tunnels"]:
        deepest = max(deepest, depth(room))
    return 1 + deepest


def main():
    print(f"Rooms: {count_rooms(CAVE_MAP)}")
    print(f"Gold: {total_gold(CAVE_MAP)}")
    print(f"Depth: {depth(CAVE_MAP)}")
    vault = find_room(CAVE_MAP, "Hidden Vault")
    print(f"Found: {vault['name']} with {vault['gold']} gold")
    print(f"Missing room: {find_room(CAVE_MAP, 'Treasury')}")


if __name__ == "__main__":
    main()