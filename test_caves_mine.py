import unittest

import caves


class TestCavesMine(unittest.TestCase):
    def setUp(self):
        self.cave = {
            "name": "Gate", "gold": 5, "tunnels": [
                {"name": "Armory", "gold": 25, "tunnels": []},
                {"name": "Cellar", "gold": 50, "tunnels": []},
            ],
        }

    def test_find_room_missing(self):
        self.assertIs(caves.find_room(self.cave, "Library"), None)

    def test_find_room_returns_same_dictionary(self):
        cellar = self.cave["tunnels"][1]
        self.assertIs(caves.find_room(self.cave, "Cellar"), cellar)


if __name__ == "__main__":
    unittest.main()