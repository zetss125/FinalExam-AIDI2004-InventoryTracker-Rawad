# Final Exam AIDI 2004 - Rawad

class InventoryTracker:
    def __init__(self):
        self.inventory = {}

    def addItem(self, name, quantity):
        self.inventory[name] = quantity

    def updateStock(self, item_name, new_quantity):
        """Updates the quantity of an existing inventory item."""
        self.inventory[item_name] = new_quantity