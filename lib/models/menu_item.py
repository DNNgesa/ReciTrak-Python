from lib.utils.validators import validate_greaterthan_zero

class MenuItem:
    def __init__(self, recipe_id, dish_name, price, serving_portions=1):
        self.recipe_id = recipe_id
        self.dish_name = dish_name
        self.price = price
        self.serving_portions = serving_portions

    @property
    def recipe_id(self):
        return self._recipe_id

    @recipe_id.setter
    def recipe_id(self, value):
        if value is None or not str(value).strip():
            raise ValueError("Recipe ID cannot be empty.")
        self._recipe_id = str(value).strip()

    @property
    def dish_name(self):
        return self._dish_name

    @dish_name.setter
    def dish_name(self, value):
        if value is None or not str(value).strip():
            raise ValueError("Dish name cannot be empty.")
        self._dish_name = str(value).strip()

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if isinstance(value, bool):
            raise ValueError("Price must be a valid number.")
        try:
            numeric_price = float(value)
        except (TypeError, ValueError):
            raise ValueError("Price must be a valid number.")
        if numeric_price < 0:
            raise ValueError("Price cannot be negative.")
        self._price = round(numeric_price, 2)

    @property
    def serving_portions(self):
        return self._serving_portions

    @serving_portions.setter
    def serving_portions(self, value):
        self._serving_portions = validate_greaterthan_zero(value, "Serving portions")

    def __str__(self):
        return (
            f"{self.dish_name} (Recipe ID: {self.recipe_id}) "
            f"| Serving: {self.serving_portions} portion(s) | Price: KES {self.price:.2f}"
        )
