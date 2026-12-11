import re
from datetime import datetime


class Organization:
    """Parent class for Restaurants and Suppliers."""

    def __init__(self, kra_pin, business_name, po_box, org_id=None):
        self.org_id = org_id or datetime.now().strftime("%Y%m%d%H%M%S%f")
        self.kra_pin = kra_pin
        self.business_name = business_name
        self.po_box = po_box

    @property
    def kra_pin(self):
        return self._kra_pin

    @kra_pin.setter
    def kra_pin(self, value):
        if value is None or not re.match(r"^[PA]\d{9}[A-Z]$", str(value).strip().upper()):
            raise ValueError("Invalid KRA PIN format (e.g., P051234567X).")
        self._kra_pin = str(value).strip().upper()

    @property
    def business_name(self):
        return self._business_name

    @business_name.setter
    def business_name(self, value):
        if value is None or not str(value).strip():
            raise ValueError("Business name cannot be empty.")
        self._business_name = str(value).strip()

    @property
    def po_box(self):
        return self._po_box

    @po_box.setter
    def po_box(self, value):
        if value is None or not str(value).strip():
            raise ValueError("P.O. Box cannot be empty.")
        self._po_box = str(value).strip()

    def __str__(self):
        return f"[{self.org_id}] {self.business_name} | KRA PIN: {self.kra_pin} | P.O. Box: {self.po_box}"
