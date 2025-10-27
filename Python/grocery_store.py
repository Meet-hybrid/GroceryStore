grocery_list = []

def add_item(item):
	if item == "":
		raise ValueError("Item name cannot be empty")
	grocery_list.append(item)
	return "Item added successfully"

def remove_item(item):
	if item not in grocery_list:
		raise ValueError("Item not found in grocery list")
	grocery_list.remove(item)
	return "Item removed successfully"

def show_items():
	if not grocery_list:
		return "No items in grocery list"
	else:
		items = ""
		for item in grocery_list:
			items += item + "\n"
		return items