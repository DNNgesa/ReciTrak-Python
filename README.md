# ReciTrak Python CLI

A Command-Line Interface (CLI) application for managing **Restaurants**, **Suppliers**, and **Menu Items**.

---

## Development Progress & Architecture

### 1. Project Setup
- **Environment:** Initialized `ReciTrak-Python` with `pipenv` and configured `.gitignore` to exclude virtual environments (`.venv/`), Python bytecode (`__pycache__/`), and local editor settings.

### 2. Establish Parent Class `Organization` Class (`organization.py`)
- **Parent Class (`Organization`):** Created the foundational business entity class shared by both `Restaurant` and `Supplier`.
- **Automatic Timestamp IDs:** Generates a unique chronological `org_id` using `datetime.now().strftime("%Y%m%d%H%M%S%f")` when creating new records.
- **Encapsulation (`@property`):** Protects and validates core business attributes via getters and setters:
  - `kra_pin`: Validates standard Kenyan KRA PIN format (`^[PA]\d{9}[A-Z]$`, e.g., `P051234567X`) and normalizes input to uppercase.
  - `business_name`: Ensures a non-empty, trimmed string.
  - `po_box`: Ensures a non-empty, trimmed postal address string.
