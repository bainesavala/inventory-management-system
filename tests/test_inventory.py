import unittest
from src.inventory import Inventory


class InventoryTests(unittest.TestCase):
    def setUp(self):
        self.inventory = Inventory()

    def test_add_stock(self):
        self.assertEqual(self.inventory.add("DEMO-001", 10), 10)
        self.assertEqual(self.inventory.add("DEMO-001", 5), 15)

    def test_remove_stock(self):
        self.inventory.add("DEMO-001", 10)
        self.assertEqual(self.inventory.remove("DEMO-001", 3), 7)

    def test_insufficient_stock(self):
        with self.assertRaises(ValueError):
            self.inventory.remove("DEMO-001", 1)

    def test_unknown_sku(self):
        self.assertEqual(self.inventory.available("DEMO-002"), 0)

    def test_remove_invalid_quantity(self):
        with self.assertRaises(ValueError):
            self.inventory.remove("DEMO-001", -1)


    def test_add_negative_quantity(self):
        self.inventory.add("DEMO-001", 10)
        with self.assertRaises(ValueError):
            self.inventory.add("DEMO-001", -5)
        self.assertEqual(self.inventory.available("DEMO-001"), 10)

    def test_add_zero_quantity(self):
        with self.assertRaises(ValueError):
            self.inventory.add("DEMO-001", 0)
        self.assertEqual(self.inventory.available("DEMO-001"), 0)

if __name__ == "__main__":
    unittest.main()
