from lib.utils.validators import validate_greaterthan_zero


class RestaurantInventory:
    def __init__(self, item_name, quantity_in_stock=0, reorder_level=5):
        self.item_name = item_name
        self.quantity_in_stock = quantity_in_stock
        self.reorder_level = reorder_level

    @property
    def item_name(self):
        return self._item_name

    @item_name.setter
    def item_name(self, value):
        if value is None or not str(value).strip():
            raise ValueError("Item name cannot be empty.")
        self._item_name = str(value).strip()

    @property
    def quantity_in_stock(self):
        return self._quantity_in_stock

    @quantity_in_stock.setter
    def quantity_in_stock(self, value):
        if isinstance(value, bool):
            raise ValueError("Quantity in stock must be a valid number.")
        try:
            numeric_qty = float(value)
        except (TypeError, ValueError):
            raise ValueError("Quantity in stock must be a valid number.")
        if numeric_qty < 0:
            raise ValueError("Quantity in stock cannot be negative.")
        self._quantity_in_stock = int(numeric_qty) if numeric_qty.is_integer() else round(numeric_qty, 4)

    @property
    def reorder_level(self):
        return self._reorder_level

    @reorder_level.setter
    def reorder_level(self, value):
        if isinstance(value, bool):
            raise ValueError("Reorder level must be a valid number.")
        try:
            numeric_level = float(value)
        except (TypeError, ValueError):
            raise ValueError("Reorder level must be a valid number.")
        if numeric_level < 0:
            raise ValueError("Reorder level cannot be negative.")
        self._reorder_level = int(numeric_level) if numeric_level.is_integer() else round(numeric_level, 4)

    def restock(self, amount):
        valid_amount = validate_greaterthan_zero(amount, "Restock amount")
        self.quantity_in_stock += valid_amount

    def consume(self, amount):
        valid_amount = validate_greaterthan_zero(amount, "Consume amount")
        if valid_amount > self.quantity_in_stock:
            raise ValueError(
                f"Insufficient stock for {self.item_name} "
                f"(available: {self.quantity_in_stock}, needed: {valid_amount})."
            )
        self.quantity_in_stock -= valid_amount

    def is_low_stock(self):
        return self.quantity_in_stock <= self.reorder_level

    def __str__(self):
        status = "LOW STOCK!" if self.is_low_stock() else "OK"
        return (
            f"{self.item_name}: {self.quantity_in_stock} in stock "
            f"(Reorder Level: {self.reorder_level}) [{status}]"
        )
