class RestaurantInventory:

    def __init__(self, restaurant_id, product_id, quantity_in_stock=0, reorder_level=5, branch="Branch 1"):
        self.restaurant_id = restaurant_id
        self.product_id = product_id
        self.branch = branch
        self.quantity_in_stock = quantity_in_stock
        self.reorder_level = reorder_level

    @property
    def quantity_in_stock(self):
        return self._quantity_in_stock

    @quantity_in_stock.setter
    def quantity_in_stock(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value < 0:
            raise ValueError("Quantity in stock cannot be a negative number.")
        self._quantity_in_stock = int(value) if float(value).is_integer() else round(float(value), 2)

    @property
    def reorder_level(self):
        return self._reorder_level

    @reorder_level.setter
    def reorder_level(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value < 0:
            raise ValueError("Reorder level cannot be a negative number.")
        self._reorder_level = int(value) if float(value).is_integer() else round(float(value), 2)

    def restock(self, amount):
        if isinstance(amount, bool) or not isinstance(amount, (int, float)) or amount <= 0:
            raise ValueError("Restock amount must be greater than zero.")
        self.quantity_in_stock += amount

    def consume(self, amount):
        if isinstance(amount, bool) or not isinstance(amount, (int, float)) or amount <= 0:
            raise ValueError("Consumption amount must be greater than zero.")
        if amount > self.quantity_in_stock:
            raise ValueError("Insufficient stock available in branch inventory.")
        self.quantity_in_stock -= amount

    def is_low_stock(self):
        return self.quantity_in_stock <= self.reorder_level

    def __str__(self):
        status = "LOW STOCK!" if self.is_low_stock() else "OK"
        return (
            f"Restaurant: {self.restaurant_id} ({self.branch}) | Product ID: {self.product_id} "
            f"| Stock: {self.quantity_in_stock} (Reorder at: {self.reorder_level}) [{status}]"
        )
