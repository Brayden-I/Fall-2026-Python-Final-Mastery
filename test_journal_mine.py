import os
import unittest
import tempfile

import journal

class TestJournalMine(unittest.TestCase):
    def setUp(self): # This is the setup method that the unittest will create it's own path to leave legitimate data untouched
        folder = tempfile.mkdtemp()
        self.path = os.path.join(folder, "journal.txt")

    def test_place_with_a_space(self):
        path = "test_space.txt"
        with open(path, "w") as file:
            file.write("")
        journal.add_entry(path, "Glow Worm Grotto", 12)
        self.assertEqual(journal.read_entries(path), [("Glow Worm Grotto", 12)])
        
    def test_total_after_three_entries(self):
        journal.add_entry(self.path, "Mushroom Hall", 15)
        journal.add_entry(self.path, "Echo Chamber", 5)
        journal.add_entry(self.path, "Crystal Gallery", 40)
        
        self.assertEqual(journal.total_gold(self.path), 60)

if __name__ == "__main__":
    unittest.main()