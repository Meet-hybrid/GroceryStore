import unittest
from grocery_store import *

class TestGroceryManager(unittest.TestCase):

	def test_if_function_exists(self):
		add_item("Bread")

	def test_add_item(self):
		result = add_item("Milk")
		self.assertEqual(result, "Item added successfully")

	def test_add_empty_item_raises_error(self):
		self.assertRaises(ValueError, add_item, "")

	def test_remove_item(self):
		result = remove_item("Milk")
		self.assertEqual(result, "Item removed successfully")

	def test_remove_nonexistent_item_raises_error(self):
		self.assertRaises(ValueError, remove_item, "Fish")

	def test_show_items(self):
		add_item("Rice")
		add_item("Beans")
		result = show_items()
		self.assertEqual(result, "Bread\nRice\nBeans\n")