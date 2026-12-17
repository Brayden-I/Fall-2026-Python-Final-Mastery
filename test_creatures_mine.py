import unittest

import creatures


class TestCreaturesMine(unittest.TestCase):
    def test_unassigned_health_returns_typerror(self):
        with self.assertRaises(TypeError):
            creatures.Creature("Thing")

    def test_damage_does_not_go_below_zero(self):
        thing = creatures.Creature("Thing", 10)
        thing.take_damage(25)
        self.assertEqual(thing.health, 0)
        self.assertFalse(thing.is_alive())


if __name__ == "__main__":
    unittest.main()