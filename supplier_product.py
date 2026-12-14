class SupplierProduct:

    def __init__(self, supplier_id, product_id, price, quantity_in_stock=0, depot="Depot 1"):
        self.supplier_id = supplier_id
        self.product_id = product_id
        self.depot = depot
        self.price = price
        self.quantity_in_stock = quantity_in_stock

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

    @property
    def quantity_in_stock(self):
        return self._quantity_in_stock

    @quantity_in_stock.setter
    def quantity_in_stock(self, value):
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            raise ValueError("Quantity in stock cannot be negative.")
        self._quantity_in_stock = value

    def __str__(self):
        return (
            f"Supplier: {self.supplier_id} ({self.depot}) "
            f"| Product ID: {self.product_id} | Price: KES {self.price:.2f} "
            f"| Stock: {self.quantity_in_stock} unit(s)"
        )
