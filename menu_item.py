from datetime import datetime

class MenuItem:

    def __init__(self, name, item_id=None):
        self.item_id = item_id or datetime.now().strftime("%Y%m%d%H%M%S%f")
        self.name = name

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if value is None or not str(value).strip():
            raise ValueError("Menu item name cannot be empty.")
        self._name = str(value).strip()

    def __str__(self):
        return f"[{self.item_id}] {self.name}"
