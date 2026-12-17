import unittest

from guildtools import dice, loot


class TestGuildtoolsMine(unittest.TestCase):
    def test_roll_many_returns_list(self):
        self.assertIsInstance(dice.roll_many(3, 6), list)

    def test_bonus_is_allowed_value(self):
        self.assertIn(loot.bonus_gold(), [10, 20, 30, 40, 50, 60])


if __name__ == "__main__":
    unittest.main()