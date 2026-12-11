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

### 3. `Restaurant` Child Class (`restaurant.py`)
- **Inheritance (`Restaurant(Organization)`):** Inherits `org_id`, `kra_pin`, `business_name`, and `po_box` validation from `Organization` using `super().__init__()`.
- **Multiple Cuisine Types (`cuisine_types`):** Encapsulates a validated list of non-empty cuisine types and provides `add_cuisine()` to add more cuisines without duplicates.
- **Automatic Numbered Branches:** Initializes every new restaurant with `["Branch 1"]` and provides `add_branch()` to automatically generate sequential branches (`Branch 2`, `Branch 3`, etc.).

### 4. `Supplier` Child Class (`supplier.py`)
- **Inheritance (`Supplier(Organization)`):** Inherits `org_id`, `kra_pin`, `business_name`, and `po_box` validation from `Organization` via `super().__init__()`.
- **Multiple Supply Categories (`supply_categories`):** Mirrors `Restaurant.cuisine_types` by encapsulating a validated, duplicate-free list of supply categories and providing `add_category()`.
- **Encapsulation (`lead_time_hours`):** Validates via `@property` and `@lead_time_hours.setter` that delivery lead time is a non-negative integer in hours (defaulting to `24` hours).
