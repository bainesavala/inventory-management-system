class Inventory:
    def __init__(self):
        self.stock = {}

    def add(self, sku, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
        self.stock[sku] = self.stock.get(sku, 0) + quantity
        return self.stock[sku]


    def remove(self, sku, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
        if quantity > self.stock.get(sku, 0):
            raise ValueError("Insufficient stock")
        self.stock[sku] -= quantity
        return self.stock[sku]

    def available(self, sku):
        return self.stock.get(sku, 0)
