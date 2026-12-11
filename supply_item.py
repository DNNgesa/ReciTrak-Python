from datetime import datetime

class SupplyItem:

    def __init__(self, brand_name, item_name, measurement, unit, category, supply_item_id=None):
        self.supply_item_id = supply_item_id or datetime.now().strftime("%Y%m%d%H%M%S%f")
        self.brand_name = brand_name
        self.item_name = item_name
        self.measurement = measurement
        self.unit = unit
        self.category = category

    @property
    def brand_name(self):
        return self._brand_name

    @brand_name.setter
    def brand_name(self, value):
        if value is None or not str(value).strip():
            raise ValueError("Brand name cannot be empty.")
        self._brand_name = str(value).strip()

    @property
    def item_name(self):
        return self._item_name

    @item_name.setter
    def item_name(self, value):
        if value is None or not str(value).strip():
            raise ValueError("Item name cannot be empty.")
        self._item_name = str(value).strip()

    @property
    def measurement(self):
        return self._measurement

    @measurement.setter
    def measurement(self, value):
        try:
            numeric_measurement = float(value)
        except (TypeError, ValueError):
            raise ValueError("Measurement must be a valid number (e.g., 500).")
        if numeric_measurement <= 0:
            raise ValueError("Measurement must be greater than zero.")
        self._measurement = int(numeric_measurement) if numeric_measurement.is_integer() else numeric_measurement

    @property
    def unit(self):
        return self._unit

    @unit.setter
    def unit(self, value):
        if value is None or not str(value).strip():
            raise ValueError("Unit of measurement cannot be empty (e.g., ml, kg, g, pcs).")
        self._unit = str(value).strip()

    @property
    def category(self):
        return self._category

    @category.setter
    def category(self, value):
        if value is None or not str(value).strip():
            raise ValueError("Category cannot be empty.")
        self._category = str(value).strip()

    def __str__(self):
        return (
            f"[{self.supply_item_id}] {self.brand_name} - {self.item_name} "
            f"[{self.category}] ({self.measurement} {self.unit})"
        )
