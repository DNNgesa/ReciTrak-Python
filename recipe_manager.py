class RecipeItem:
    """Links a branch-specific RestaurantMenuItem to a Product ingredient, batch quantity, and portion yield."""

    def __init__(self, menu_item_id, product_id, quantity_required, portion_yield=1):
        self.menu_item_id = menu_item_id
        self.product_id = product_id
        self.quantity_required = quantity_required
        self.portion_yield = portion_yield

    @property
    def quantity_required(self):
        return self._quantity_required

    @quantity_required.setter
    def quantity_required(self, value):
        try:
            numeric_qty = float(value)
        except (TypeError, ValueError):
            raise ValueError("Quantity required must be a valid number.")
        if numeric_qty <= 0:
            raise ValueError("Quantity required cannot be zero or negative.")
        self._quantity_required = int(numeric_qty) if numeric_qty.is_integer() else round(numeric_qty, 4)

    @property
    def portion_yield(self):
        return self._portion_yield

    @portion_yield.setter
    def portion_yield(self, value):
        if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
            raise ValueError("Portion yield must be a positive integer (e.g., 1 for single serving, 5 for bulk).")
        self._portion_yield = value

    def __str__(self):
        return (
            f"Restaurant Menu Item ID: {self.menu_item_id} "
            f"| Ingredient Product ID: {self.product_id} "
            f"| Batch Qty: {self.quantity_required} (Yields {self.portion_yield} portion(s))"
        )
