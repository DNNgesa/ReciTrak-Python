from lib.models.organization import Organization
from lib.utils.validators import validate_greaterthan_zero


class Supplier(Organization):
    def __init__(self, kra_pin, business_name, po_box, location, lead_time_hours=24, depot=None):
        super().__init__(kra_pin, business_name, po_box)
        self.lead_time_hours = lead_time_hours
        if depot:
            self.depot = list(depot)
        else:
            if location is None or not str(location).strip():
                raise ValueError("Location cannot be empty.")
            self.depot = [f"Depot 1 ({str(location).strip()})"]

    @property
    def lead_time_hours(self):
        return self._lead_time_hours

    @lead_time_hours.setter
    def lead_time_hours(self, value):
        self._lead_time_hours = validate_greaterthan_zero(value, "Lead time")

    def add_depot(self, location):
        if location is None or not str(location).strip():
            raise ValueError("Location cannot be empty.")
        next_depot = f"Depot {len(self.depot) + 1} ({str(location).strip()})"
        self.depot.append(next_depot)
        return next_depot

    def __str__(self):
        depot_display = ", ".join(self.depot)
        return (
            f"[{self.kra_pin}] {self.business_name} | Depots: [{depot_display}] "
            f"| Lead Time: {self.lead_time_hours} hr(s) | P.O. Box: {self.po_box}"
        )
