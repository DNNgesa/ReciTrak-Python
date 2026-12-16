from datetime import datetime
from lib.utils.validators import validate_greaterthan_zero

class Recipe:
    def __init__(self, dish_name, batch_yield=1, ingredients=None, recipe_id=None):
        self.recipe_id = recipe_id or datetime.now().strftime("%Y%m%d%H%M%S%f")
        self.dish_name = dish_name
        self.batch_yield = batch_yield
        self.ingredients = {}
        if ingredients:
            for item_name, details in ingredients.items():
                self.add_ingredient(item_name, details["quantity"], details["unit"])

    @property
    def dish_name(self):
        return self._dish_name

    @dish_name.setter
    def dish_name(self, value):
        if value is None or not str(value).strip():
            raise ValueError("Dish name cannot be empty.")
        self._dish_name = str(value).strip()

    @property
    def batch_yield(self):
        return self._batch_yield

    @batch_yield.setter
    def batch_yield(self, value):
        self._batch_yield = validate_greaterthan_zero(value, "Batch yield")

    def add_ingredient(self, item_name, quantity_required, unit):
        if item_name is None or not str(item_name).strip():
            raise ValueError("Item name cannot be empty.")
        if unit is None or not str(unit).strip():
            raise ValueError("Unit of measurement cannot be empty.")

        valid_qty = validate_greaterthan_zero(quantity_required, "Quantity required")
        self.ingredients[str(item_name).strip()] = {
            "quantity": int(valid_qty) if float(valid_qty).is_integer() else round(float(valid_qty), 4),
            "unit": str(unit).strip(),
        }

    def calculate_cost(self, unit_prices):
        if not self.ingredients:
            raise ValueError("Recipe has no ingredients to calculate cost.")

        total_cost = 0.0
        for item_name, details in self.ingredients.items():
            if item_name not in unit_prices:
                raise ValueError(f"Missing unit price for: {item_name}.")
            total_cost += details["quantity"] * unit_prices[item_name]

        return round(total_cost, 2)

    @classmethod
    def from_dict(cls, data):
        return cls(
            dish_name=data["dish_name"],
            batch_yield=data.get("batch_yield", 1),
            ingredients=data.get("ingredients", {}),
            recipe_id=data["recipe_id"],
        )

    def __str__(self):
        formatted_ingredients = ", ".join(
            f"{name}: {details['quantity']} {details['unit']}"
            for name, details in self.ingredients.items()
        )
        return (
            f"[{self.recipe_id}] {self.dish_name} "
            f"| Batch Yield: {self.batch_yield} portion(s) | Ingredients: [{formatted_ingredients}]"
        )
