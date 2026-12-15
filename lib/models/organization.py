from lib.utils.validators import validate_kra_pin

class Organization:

    def __init__(self, kra_pin, business_name, po_box):
        self.kra_pin = kra_pin
        self.business_name = business_name
        self.po_box = po_box

    @property
    def kra_pin(self):
        return self._kra_pin

    @kra_pin.setter
    def kra_pin(self, value):
        self._kra_pin = validate_kra_pin(value)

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
        return f"[{self.kra_pin}] {self.business_name} | P.O. Box: {self.po_box}"
