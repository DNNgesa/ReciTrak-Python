from lib.models.organization import Organization

class Restaurant(Organization):
    def __init__(self, kra_pin, business_name, po_box, location, branches=None):
        super().__init__(kra_pin, business_name, po_box)
        if branches:
            self.branches = list(branches)
        else:
            if location is None or not str(location).strip():
                raise ValueError("Location cannot be empty.")
            self.branches = [f"Branch 1 ({str(location).strip()})"]

    def add_branch(self, location):
        if location is None or not str(location).strip():
            raise ValueError("Location cannot be empty.")
        next_branch = f"Branch {len(self.branches) + 1} ({str(location).strip()})"
        self.branches.append(next_branch)
        return next_branch

    @classmethod
    def from_dict(cls, data):
        return cls(
            kra_pin=data["kra_pin"],
            business_name=data["business_name"],
            po_box=data["po_box"],
            location="",
            branches=data["branches"],
        )

    def __str__(self):
        branches_display = ", ".join(self.branches)
        return f"[{self.kra_pin}] {self.business_name} | Branches: [{branches_display}] | P.O. Box: {self.po_box}"
