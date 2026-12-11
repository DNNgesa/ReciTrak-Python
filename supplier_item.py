from datetime import datetime

class SupplierItem:

    def __init__(self, supplier_id, supply_item_id, price, depot="Depot 1", listing_id=None):
        self.listing_id = listing_id or datetime.now().strftime("%Y%m%d%H%M%S%f")
        self.supplier_id = supplier_id
        self.supply_item_id = supply_item_id
        self.depot = depot
        self.price = price

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        try:
            numeric_price = float(value)
        except (TypeError, ValueError):
            raise ValueError("Price must be a valid number.")
        if numeric_price < 0:
            raise ValueError("Price cannot be negative.")
        self._price = round(numeric_price, 2)

    def __str__(self):
        return (
            f"[{self.listing_id}] Supplier: {self.supplier_id} ({self.depot}) "
            f"| Supply Item ID: {self.supply_item_id} | Price: KES {self.price:.2f}"
        )
