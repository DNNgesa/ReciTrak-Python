from datetime import datetime

class RestaurantMenuItem:

    def __init__(self, restaurant_id, item_id, price, categories, branch="Branch 1", menu_item_id=None):
        self.menu_item_id = menu_item_id or datetime.now().strftime("%Y%m%d%H%M%S%f")
        self.restaurant_id = restaurant_id
        self.item_id = item_id
        self.branch = branch
        self.price = price
        self.categories = categories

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
    def categories(self):
        return self._categories

    @categories.setter
    def categories(self, values):
        if isinstance(values, str):
            values = [values]
        if not values or not isinstance(values, (list, tuple, set)):
            raise ValueError("Provide at least one category.")

        valid_categories = []
        for item in values:
            if item is None or not str(item).strip():
                raise ValueError("Category cannot be empty.")
            if str(item).strip() not in valid_categories:
                valid_categories.append(str(item).strip())

        self._categories = valid_categories

    def add_category(self, category):
        if category is None or not str(category).strip():
            raise ValueError("Category cannot be empty.")
        if str(category).strip() not in self._categories:
            self._categories.append(str(category).strip())

    def __str__(self):
        categories_display = ", ".join(self.categories)
        return (
            f"[{self.menu_item_id}] Restaurant: {self.restaurant_id} ({self.branch}) "
            f"| Item ID: {self.item_id} | Categories: [{categories_display}] "
            f"| Price: KES {self.price:.2f}"
        )
