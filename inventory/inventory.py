# CLI Inventory & Stock Manager (OOP + JSON Persistence)
import json
from pathlib import Path

# TODO 1: Import the required modules: json and Path (from pathlib).
# Define FILE_PATH pointing to "inventory.json" in the same directory as this script
# using Path(__file__).with_name("inventory.json").

# TODO 2: Define the Product class with:
# - __init__(self, name, price, quantity, category="General"):
#   Clean and normalize name and category (.strip().title()), and store price (float)
#   and quantity (int) as instance attributes.
# - restock(self, amount): Add amount to self.quantity (validate that amount > 0).
# - sell(self, amount): If amount <= 0 or amount > self.quantity, return False
#   (without modifying stock). If there is enough stock, subtract amount from
#   self.quantity and return True.
# - to_dict(self): Return a dictionary with the keys:
#   "name", "price", "quantity", and "category".
# - @classmethod from_dict(cls, data): Take a dictionary loaded from JSON and
#   return a new Product instance using cls(...).

# TODO 3: Define the persistence functions:
# - save_inventory(filepath, products): Convert the list of Product objects into
#   a list of dictionaries (use a list comprehension with .to_dict()) and write
#   it to filepath using json.dump(..., indent=4).
# - load_inventory(filepath): Use try/except (FileNotFoundError, json.JSONDecodeError)
#   to read filepath with json.load() and rebuild each item using Product.from_dict().
#   If the file does not exist or is empty, return [].

# TODO 4: Load the initial inventory into a variable (e.g., inventory = load_inventory(FILE_PATH)).

# TODO 5: Define helper functions for the menu actions (or structure them cleanly):
# - Add a new product (if a product with that name already exists, notify the user
#   or ask if they want to restock it instead of creating a duplicate).
# - View all products in a clean format (name, category, price, current stock,
#   and total value per item: price * quantity).
# - Restock an existing product.
# - Record a sale (sell) for an existing product and display the sale total.
# - Filter low-stock products (e.g., quantity <= 3 using a list comprehension).

# TODO 6: Create the main interactive loop (while) with the menu:
# 1. Add Product
# 2. View Inventory
# 3. Restock Product
# 4. Sell Product
# 5. Low Stock Alert
# 6. Quit
# Make sure to call save_inventory(FILE_PATH, inventory) whenever a product is
# added, restocked, or sold.

FILE_PATH = Path(__file__).with_name("inventory.json") # Anchor inventory.json in the same folder as this script (__file__), regardless of terminal working directory

class Product:
    def __init__(self, name, price, quantity, category="General"):
        self.name = name.strip().title()
        self.price = float(price)
        self.quantity = int(quantity)
        self.category = category.strip().title()

    def restock(self, amount):
        if amount > 0:
            self.quantity += amount

    def sell(self, amount):
        if amount <= 0 or amount > self.quantity:
            return False
        else:
            self.quantity -= amount
            return True

    def to_dict(self):
        return {
            "name": self.name,
            "price": self.price,
            "quantity": self.quantity,
            "category": self.category
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data["price"], data["quantity"], data["category"])