from organization import Organization


class Restaurant(Organization):

    def __init__(self, kra_pin, business_name, po_box, cuisine_types, branches=None, org_id=None):
        super().__init__(kra_pin, business_name, po_box, org_id=org_id)
        self.cuisine_types = cuisine_types
        self.branches = list(branches) if branches else ["Branch 1"]

    @property
    def cuisine_types(self):
        return self._cuisine_types

    @cuisine_types.setter
    def cuisine_types(self, values):
        if isinstance(values, str):
            values = [values]
        if not values or not isinstance(values, (list, tuple, set)):
            raise ValueError("Provide at least one cuisine type.")

        valid_cuisines = []
        for item in values:
            if item is None or not str(item).strip():
                raise ValueError("Cuisine type cannot be empty.")
            if str(item).strip() not in valid_cuisines:
                valid_cuisines.append(str(item).strip())

        self._cuisine_types = valid_cuisines

    def add_cuisine(self, cuisine):
        if cuisine is None or not str(cuisine).strip():
            raise ValueError("Cuisine type cannot be empty.")
        if str(cuisine).strip() not in self._cuisine_types:
            self._cuisine_types.append(str(cuisine).strip())

    def add_branch(self):
        next_branch = f"Branch {len(self.branches) + 1}"
        self.branches.append(next_branch)
        return next_branch

    def __str__(self):
        cuisines_display = ", ".join(self.cuisine_types)
        branches_display = ", ".join(self.branches)
        return (
            f"[{self.org_id}] {self.business_name} | Cuisines: [{cuisines_display}] "
            f"| Branches: [{branches_display}] | KRA PIN: {self.kra_pin} | P.O. Box: {self.po_box}"
        )
