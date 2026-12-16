from lib.utils.validators import validate_greaterthan_zero

class RestaurantInventory:
    def __init__(self, item_name, unit, quantity_in_stock=0, reorder_level=None):
        self.item_name = item_name
        self.unit = unit
        self.quantity_in_stock = quantity_in_stock
        if reorder_level is None:
            self.reorder_level = 1000 if self.unit.lower() in ("g", "ml") else 5
        else:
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
    def unit(self):
        return self._unit

    @unit.setter
    def unit(self, value):
        if value is None or not str(value).strip():
            raise ValueError("Unit cannot be empty.")
        self._unit = str(value).strip()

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
        self._reorder_level = validate_greaterthan_zero(value, "Reorder level")

    def restock(self, amount):
        valid_amount = validate_greaterthan_zero(amount, "Restock amount")
        self.quantity_in_stock += valid_amount

    def consume(self, amount):
        valid_amount = validate_greaterthan_zero(amount, "Consume amount")
        if valid_amount > self.quantity_in_stock:
            raise ValueError(
                f"Insufficient stock for {self.item_name} "
                f"(available: {self.quantity_in_stock} {self.unit}, needed: {valid_amount} {self.unit})."
            )
        self.quantity_in_stock -= valid_amount

    def is_low_stock(self):
        return self.quantity_in_stock <= self.reorder_level

    @classmethod
    def from_dict(cls, data):
        return cls(
            item_name=data["item_name"],
            unit=data["unit"],
            quantity_in_stock=data["quantity_in_stock"],
            reorder_level=data.get("reorder_level"),
        )

    def __str__(self):
        status = "LOW STOCK!" if self.is_low_stock() else "OK"
        return (
            f"{self.item_name}: {self.quantity_in_stock} {self.unit} in stock "
            f"(Reorder Level: {self.reorder_level} {self.unit}) [{status}]"
        )
