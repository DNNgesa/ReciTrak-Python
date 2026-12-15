from datetime import datetime
from lib.utils.validators import validate_greaterthan_zero

class Product:
    def __init__(self, brand_name, item_name, measurement, unit, category, unit_price, product_id=None):
        self.product_id = product_id or datetime.now().strftime("%Y%m%d%H%M%S%f")
        self.brand_name = brand_name
        self.item_name = item_name
        self.measurement = measurement
        self.unit = unit
        self.category = category
        self.unit_price = unit_price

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
        valid_measurement = validate_greaterthan_zero(value, "Measurement")
        self._measurement = (
            int(valid_measurement) if float(valid_measurement).is_integer() else round(float(valid_measurement), 4)
        )

    @property
    def unit(self):
        return self._unit

    @unit.setter
    def unit(self, value):
        if value is None or not str(value).strip():
            raise ValueError("Unit of measurement cannot be empty.")
        self._unit = str(value).strip()

    @property
    def category(self):
        return self._category

    @category.setter
    def category(self, value):
        if value is None or not str(value).strip():
            raise ValueError("Category cannot be empty.")
        self._category = str(value).strip()

    @property
    def unit_price(self):
        return self._unit_price

    @unit_price.setter
    def unit_price(self, value):
        valid_price = validate_greaterthan_zero(value, "Unit price")
        self._unit_price = round(float(valid_price), 2)

    def __str__(self):
        return (
            f"[{self.product_id}] {self.brand_name} - {self.item_name} "
            f"[{self.category}] ({self.measurement} {self.unit}) | KES {self.unit_price:.2f}"
        )
