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

### 6. Shared `Product` & `SupplierProduct` Many-to-Many Architecture (`product.py`, `supplier_product.py`)

Procurement across multiple suppliers and depots: **the same standardized product (e.g., *Brookside Fresh Milk — 500 ml*) can be stocked by multiple suppliers and depots, yet each supplier sets their own price and tracks its own stock quantity without duplicating core product specifications.**

#### Architectural Breakdown
- **Shared Wholesale Catalog (`Product` in `product.py`):**
  - Defines each standardized product once (`product_id`, `brand_name`, `item_name`, `measurement`, `unit`, `category`), ensuring consistent product specs across the entire system.
  - Encapsulates all attributes via `@property` validation—blocking blank brand names, item names, units (e.g., *ml*, *kg*, *g*, *pcs*), or categories, while enforcing positive numeric quantities for `measurement` (e.g., `500`) and assigning a unique timestamp `product_id`.
- **Supplier Price, Depot & Inventory Listing (`SupplierProduct` in `supplier_product.py`):**
  - Connects a specific `Supplier` (`supplier_id`) and `depot` (defaulting to `"Depot 1"`) to a shared `Product` (`product_id`), establishing a true **Many-to-Many relationship** between `Supplier` and `Product`.
  - **Composite Natural Key (`supplier_id`, `depot`, `product_id`):** Uniquely identifies each product stocked at a specific supplier depot without redundant surrogate IDs.
  - **Supplier-Specific Pricing & Inventory (`@price.setter` & `@quantity_in_stock.setter`):** Validates `KES` pricing (rounded to two decimal places) and stock quantities per depot, enabling real-time depot inventory lookups and cross-supplier price comparisons.

### 7. Branch-Level `RestaurantInventory` Management (`restaurant_inventory.py`)

Managing kitchen operations across multiple restaurant branches requires tracking ingredient stock separately at each branch while referencing the shared `Product` catalog.

#### Architectural Breakdown
- **Branch Stock & Reorder Thresholds (`RestaurantInventory` in `restaurant_inventory.py`):**
  - Links a specific `Restaurant` (`restaurant_id`) and `branch` (defaulting to `"Branch 1"`) to a shared `Product` (`product_id`) via the composite key `(restaurant_id, branch, product_id)`.
  - **Encapsulation (`@quantity_in_stock.setter` & `@reorder_level.setter`):** Enforces numeric stock counts and reorder thresholds per branch.
  - **Operational Inventory Methods:** Provides `restock(amount)` for receiving supplier deliveries, `consume(amount)` (with insufficient-stock protection) for kitchen usage, and `is_low_stock()` to flag branches needing replenishment.

### 8. Branch-Specific Recipe & Bulk Yield Composition (`recipe_manager.py`)

Different restaurants and even different branches of the same restaurant often prepare the same dish using their own proprietary ingredients, batch sizes, and portion yields. Linking recipes directly to `RestaurantMenuItem` (`menu_item_id`) ensures each branch maintains independent recipe formulations.

#### Architectural Breakdown
- **Branch-Specific Recipe Mapping (`RecipeItem` in `recipe_manager.py`):**
  - Links a specific branch's `RestaurantMenuItem` (`menu_item_id`) to a wholesale `Product` (`product_id`), establishing a **Many-to-Many relationship** where one dish uses multiple ingredients and one ingredient is shared across multiple dishes.
  - **Batch Quantity & Portion Yield Encapsulation (`@quantity_required.setter` & `@portion_yield.setter`):** Supports both single-serving recipes (`portion_yield=1`) and bulk batch recipes (e.g., `portion_yield=5`), validating positive ingredient quantities and yields.

### 9. Kitchen Production & Stock Deduction (`restaurant_production_manager.py`)

Separating order execution from recipe definitions keeps business logic modular and ensures branch stock stays accurate during kitchen service.

#### Architectural Breakdown
- **Order Preparation Engine (`prepare_order()` in `restaurant_production_manager.py`):**
  - Connects `RestaurantMenuItem` → `RecipeItem` → `RestaurantInventory` strictly for that order's restaurant and branch.
  - **Bulk-to-Portion Scaling:** Calculates exact per-order ingredient usage via `(quantity_required / portion_yield) * order_quantity * portion_size`, accurately deducting single-plate orders (`order_quantity=1`) from bulk batch recipes (`portion_yield=5`) as well as half (`0.5`) or large (`1.5`) portions.
  - **All-or-Nothing Stock Verification:** Validates that all required ingredients exist in that branch's inventory in sufficient quantities before calling `consume()`, preventing partial deductions if any ingredient is short.
