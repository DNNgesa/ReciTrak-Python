# ReciTrak Python CLI

A Command-Line Interface (CLI) application built in Python for managing **Restaurant Operations**, **Recipes & Costing**, **Menu Offerings**, **Inventory Tracking**, and **Suppliers**.

---

## Architecture

### 1. Inheritance & Encapsulation (`lib/models/`)
- **`Organization` (`organization.py`):** Base parent class enforcing `kra_pin` as the sole unique identifier alongside `business_name` and `po_box`.
- **`Restaurant` (`restaurant.py`):** Inherits from `Organization` via `super().__init__()` and tracks sequential, located branches (`Branch 1 (Highridge)`, `Branch 2 (Westlands)`) via `add_branch(location)`.
- **`Supplier` (`supplier.py`):** Inherits from `Organization` via `super().__init__()` and tracks delivery `lead_time_hours` and sequential, located depots (`Depot 1 (<location>)`) via `add_depot(location)`.

### 2. Centralized Validators (`lib/utils/validators.py`)
- **`validate_kra_pin(pin)`:** Enforces Kenya's 11-character KRA PIN format (`^[AP]\d{9}[A-Z]$`, e.g., `P051234567X`).
- **`validate_po_box(po_box)`:** Enforces valid Kenyan postal box format (`12345-00100` or `P.O. Box 12345-00100`).
- **`validate_greaterthan_zero(value, field_name)`:** Blocks booleans, non-numeric inputs, zero, and negative values across measurements, prices, batch yields, serving portions, reorder levels, lead times, and order quantities.

### 3. Kitchen Operations, Costing & Persistence
- **Products (`lib/models/product.py`):** Stores brand, item name, package measurement, metric unit, category, and `KES` unit price.
- **Recipes (`lib/models/recipe.py`):** Maps ingredients by `item_name` to `{"quantity": ..., "unit": ...}`, supports multi-portion `batch_yield`, and calculates total recipe cost via `calculate_cost(unit_prices)`.
- **Menu Items (`lib/models/menu_item.py`):** Links a `Recipe` (`recipe_id` and `dish_name`) to a `KES` selling price and `serving_portions` (defaulting to `1` portion from `batch_yield`).
- **Inventory & Production (`restaurant_inventory.py`, `production_manager.py`):** Tracks metric stock (`kg`, `g`, `ml`, `litres`), flags low-stock items (`is_low_stock()`), and verifies full ingredient availability before deducting stock when preparing orders (`prepare_order()`).
- **JSON Storage (`lib/services/db_manager.py`):** Reads and writes `db.json` cleanly using `with open(...)`, reconstructing validated objects through each model's `from_dict()`.

