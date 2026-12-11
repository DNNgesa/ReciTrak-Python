from organization import Organization


class Supplier(Organization):

    def __init__(self, kra_pin, business_name, po_box, supply_categories, lead_time_hours=24, org_id=None):
        super().__init__(kra_pin, business_name, po_box, org_id=org_id)
        self.supply_categories = supply_categories
        self.lead_time_hours = lead_time_hours

    @property
    def supply_categories(self):
        return self._supply_categories

    @supply_categories.setter
    def supply_categories(self, values):
        if isinstance(values, str):
            values = [values]
        if not values or not isinstance(values, (list, tuple, set)):
            raise ValueError("Provide at least one supply category.")

        valid_categories = []
        for item in values:
            if item is None or not str(item).strip():
                raise ValueError("Supply category cannot be empty.")
            if str(item).strip() not in valid_categories:
                valid_categories.append(str(item).strip())

        self._supply_categories = valid_categories

    def add_category(self, category):
        if category is None or not str(category).strip():
            raise ValueError("Supply category cannot be empty.")
        if str(category).strip() not in self._supply_categories:
            self._supply_categories.append(str(category).strip())

    @property
    def lead_time_hours(self):
        return self._lead_time_hours

    @lead_time_hours.setter
    def lead_time_hours(self, value):
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            raise ValueError("Lead time cannot be negative (hours).")
        self._lead_time_hours = value

    def __str__(self):
        categories_display = ", ".join(self.supply_categories)
        return (
            f"[{self.org_id}] {self.business_name} | Categories: [{categories_display}] "
            f"| Lead Time: {self.lead_time_hours} hr(s) | KRA PIN: {self.kra_pin} | P.O. Box: {self.po_box}"
        )
