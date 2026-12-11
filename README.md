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
- **Automatic Numbered Depots (`depot`):** Initializes every new supplier with `["Depot 1"]` and provides `add_depot()` to automatically generate sequential depots (`Depot 2`, `Depot 3`, etc.).

### 5. `MenuItem` & `RestaurantMenuItem` Many-to-Many Architecture (`menu_item.py`, `restaurant_menu_item.py`)

Designing how menu items behave across multiple restaurants and branches: **the same dish (e.g., *Chicken Pilau*) can be offered by multiple restaurants and branches, yet each restaurant needs full control over its own pricing and menu categorization without duplicating core dish data.**

#### Architectural Breakdown
- **Shared Dish Catalog (`MenuItem` in `menu_item.py`):**
  - Stores only the core, reusable dish identity (`item_id` and `name`), ensuring a dish is created once and referenced cleanly across the system.
  - Encapsulates `name` via `@property` validation to prevent blank entries and automatically assigns a unique timestamp `item_id` when newly created while preserving saved IDs when reloaded.
- **Many-to-Many Relationship(`RestaurantMenuItem` in `restaurant_menu_item.py`):**
  - Connects a specific `Restaurant` (`restaurant_id`) and `branch` (defaulting to `"Branch 1"`) to a shared `MenuItem` (`item_id`), establishing a true **Many-to-Many relationship** between `Restaurant` and `MenuItem`.
  - **Unique Listing Identifier (`menu_item_id`):** Assigns each menu listing its own chronological timestamp ID (`menu_item_id`), making individual menu entries easy to look up, update, or remove without ambiguity.
  - **Restaurant-Specific Pricing (`@price.setter`):** Validates that each restaurant's price is a non-negative numeric value rounded to two decimal places (`KES`), allowing different restaurants or branches to price the same dish independently.
  - **Flexible Multi-Category Tagging (`@categories.setter` & `add_category()`):** Accepts a single category or a collection of categories, strips whitespace, removes duplicates, and allows restaurants to append additional categories (e.g., *Lunch*, *Chef Special*, *Gluten-Free*) dynamically.

### 5. Shared `SupplyItem` & `SupplierItem` Many-to-Many Architecture (`supply_item.py`, `supplier_item.py`)

Procurement across multiple suppliers and depots: **the same standardized product (e.g., *Brookside Fresh Milk — 500 ml*) can be stocked by multiple suppliers and depots, yet each supplier sets their own price without duplicating core product specifications.**

#### Architectural Breakdown
- **Shared Wholesale Catalog (`SupplyItem` in `supply_item.py`):**
  - Defines each standardized supply product once (`supply_item_id`, `brand_name`, `item_name`, `measurement`, `unit`, `category`), ensuring consistent product specs across the entire system.
  - Encapsulates all attributes via `@property` validation—blocking blank brand names, item names, units (e.g., *ml*, *kg*, *g*, *pcs*), or categories, while enforcing positive numeric quantities for `measurement` (e.g., `500`) and assigning a unique timestamp `supply_item_id`.
- **Supplier Price & Depot Listing (`SupplierItem` in `supplier_item.py`):**
  - Connects a specific `Supplier` (`supplier_id`) and `depot` (defaulting to `"Depot 1"`) to a shared `SupplyItem` (`supply_item_id`), establishing a true **Many-to-Many relationship** between `Supplier` and `SupplyItem`.
  - **Unique Listing Identifier (`listing_id`):** Assigns each supplier listing its own chronological timestamp ID (`listing_id`), making individual depot listings easy to look up, update, or remove without ambiguity.
  - **Supplier-Specific Pricing (`@price.setter`):** Validates that each supplier's price is a non-negative numeric value rounded to two decimal places (`KES`), allowing different suppliers or depots to price the same item independently.