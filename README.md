# ReciTrak Python

A Command-Line Interface (CLI) application for managing **Restaurant Operations**, **Recipes & Menu Pricing**, **Inventory Tracking**, and **Suppliers**.

---

## Development Progress & Architecture

### 1. Project Setup & Package Structure (`lib/`)
- **Environment:** Initialized `ReciTrak-Python` with `pipenv` and configured `.gitignore` to exclude virtual environments (`.venv/`), Python bytecode (`__pycache__/`), and local editor settings.
- **Modular `lib/` Package Architecture:** Organized the codebase into a clean **Separation of Concerns** layout separating domain models, validation helpers, business logic/persistence services, and interactive terminal menus:
  - `lib/utils/` — Centralized validation rules (`validators.py`).
  - `lib/models/` — Encapsulated classes (`organization.py`, `restaurant.py`, `supplier.py`, `product.py`, `recipe.py`, `menu_item.py`, `restaurant_inventory.py`).
  - `lib/services/` — Business logic and JSON storage (`db_manager.py`, `production_manager.py`).
  - `lib/cli/` — Interactive terminal menus (`recitrak.py`, `restaurant_cli.py`).

### 2. Centralized Validators (`lib/utils/validators.py`)
- **Shared Validation Helpers:** Extracted reusable input validation rules out of individual models so business rules remain consistent across the codebase:
  - `validate_kra_pin(pin)`: Enforces Kenya's official 11-character KRA PIN format (`^[AP]\d{9}[A-Z]$`, e.g., `P051234567X`).
  - `validate_po_box(po_box)`: Enforces valid Kenyan postal box formatting (`^(?:P\.O\.\s*Box\s*)?\d{1,6}-\d{5}$`, e.g., `12345-00100` or `P.O. Box 12345-00100`).
  - `validate_greaterthan_zero(value, field_name)`: Rejects booleans, non-numeric values, zero, and negative numbers across batch yields, ingredient quantities, package measurements, unit prices, serving portions, and order quantities.

### 3. Establish Parent Class `Organization` (`lib/models/organization.py`)
- **Parent Class (`Organization`):** Defines the foundational business entity shared by both `Restaurant` and `Supplier`, enforcing `kra_pin` as the sole unique primary identifier.
- **Encapsulation (`@property`):** Protects and validates core business attributes via getters and setters:
  - `kra_pin`: Validated via `validate_kra_pin`.
  - `business_name`: Ensures a non-empty, trimmed string.
  - `po_box`: Validated via `validate_po_box`.

### 4. `Restaurant` Child Class (`lib/models/restaurant.py`)
- **Inheritance (`Restaurant(Organization)`):** Inherits `kra_pin`, `business_name`, and `po_box` validation from `Organization` using `super().__init__()`.
- **Single-Restaurant Multi-Branch Focus:** Models a single restaurant company operating across multiple geographically located branches (e.g., `Branch 1 (Highridge)`, `Branch 2 (Westlands)`).
- **Sequential Located Branches (`add_branch(location)`):** Initializes the restaurant with its primary located branch (`Branch 1 (<location>)`) and provides `add_branch(location)` to append sequentially numbered branches with their locations.

### 5. `Supplier` Child Class (`lib/models/supplier.py`)
- **Inheritance (`Supplier(Organization)`):** Inherits `kra_pin`, `business_name`, and `po_box` validation from `Organization` via `super().__init__()`.
- **Encapsulation (`lead_time_hours`):** Validates via `@property` and `@lead_time_hours.setter` that delivery lead time is a non-negative integer in hours (defaulting to `24` hours).
- **Sequential Located Depots (`add_depot(location)`):** Initializes every new supplier with `Depot 1 (<location>)` and provides `add_depot(location)` to generate sequentially numbered depots with locations (`Depot 2 (<location>)`, etc.).

### 6. Ingredient Catalog (`lib/models/product.py`)
- **Standardized Product Definitions (`Product`):** Defines each ingredient/product once (`product_id`, `brand_name`, `item_name`, `measurement`, `unit`, `category`, `unit_price`), assigning a chronological timestamp `product_id` while keeping `item_name` human-readable across recipes and inventory.
- **Encapsulation (`@property`):** Validates non-empty strings for `brand_name`, `item_name`, `unit`, and `category`, and uses `validate_greaterthan_zero` to enforce positive numeric values for package `measurement` and `KES` `unit_price` (rounded to 2 decimal places).

### 7. Recipe Formulation & Cost Calculation (`lib/models/recipe.py`)
- **Kitchen Formulation (`Recipe`):** Separates back-of-house recipe preparation from front-of-house menu pricing (`recipe_id`, `dish_name`, `batch_yield`, `ingredients`).
- **Batch Yield & Measured Ingredients (`add_ingredient(item_name, quantity_required, unit)`):**
  - Validates `batch_yield` via `validate_greaterthan_zero` (defaulting to `1` portion per batch).
  - Maps each ingredient's `Product.item_name` to a structured dictionary (`{"quantity": ..., "unit": ...}`), supporting both single-serving and multi-portion batch recipes.
- **Total Recipe Costing (`calculate_cost(unit_prices)`):** Computes the total ingredient production cost for the entire recipe batch by multiplying each ingredient's required quantity by its `Product.unit_price`.

### 8. Menu Offerings & Serving Portions (`lib/models/menu_item.py`)
- **Menu Pricing (`MenuItem`):** Links a `Recipe` (`recipe_id` and `dish_name`) to a `KES` selling `price` and `serving_portions` (validated via `validate_greaterthan_zero`, defaulting to `1` portion from the recipe's `batch_yield`).
- **Flexible Portion Offerings:** Allows the same `Recipe` to be published as multiple menu items—such as a single plate (`serving_portions=1`) or a sharing platter (`serving_portions=2`)—with independent `KES` pricing.

### 9. Restaurant Inventory & Low-Stock Alerts (`lib/models/restaurant_inventory.py`)
- **Stock & Threshold Tracking (`RestaurantInventory`):** Tracks `quantity_in_stock` and `reorder_level` per ingredient (`item_name`), encapsulating both attributes against negative or non-numeric values.
- **Operational Inventory Methods:** Provides `restock(amount)` for adding received stock, `consume(amount)` (blocking deductions that exceed available stock) for kitchen production, and `is_low_stock()` to flag items at or below `reorder_level`.

### 10. Kitchen Production & Stock Deduction (`lib/services/production_manager.py`)
- **Proportional Order Execution (`prepare_order(menu_item, recipes, inventory_items, order_quantity=1)`):**
  - Computes total portions required (`menu_item.serving_portions * order_quantity`) and scales each recipe ingredient proportionally (`(quantity / batch_yield) * total_portions`).
  - Runs a pre-deduction verification pass across all required ingredients so partial deductions never occur if any ingredient lacks sufficient stock.

### 11. JSON Persistence & Modular CLI (`lib/services/db_manager.py`, `lib/cli/`, `main.py`)
- **Path-Safe Storage (`db_manager.py` & `db.json`):** Uses `pathlib.Path` to locate `db.json` reliably at the project root, serializing live domain objects via `save_db()` and reconstructing validated instances via `load_db()`.
- **Modular Interactive CLI (`recitrak.py`, `restaurant_cli.py`, `main.py`):** Separates top-level navigation (`recitrak.py`), restaurant/inventory/recipe/order workflows (`restaurant_cli.py`), and graceful startup/shutdown (`main.py`), catching `ValueError` exceptions cleanly without crashing.
