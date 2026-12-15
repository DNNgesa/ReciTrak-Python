from lib.models.restaurant import Restaurant
from lib.models.product import Product
from lib.models.recipe import Recipe
from lib.models.menu_item import MenuItem
from lib.models.restaurant_inventory import RestaurantInventory
from lib.services.production_manager import prepare_order
from lib.services.db_manager import save_db

def select_from_list(records, label):
    if not records:
        print(f"\nNo {label} available.")
        return None
    print(f"\n--- Select {label} ---")
    for idx, record in enumerate(records, start=1):
        print(f"{idx}. {record}")
    choice = input(f"Enter number (1-{len(records)}) or 0 to cancel: ").strip()
    if choice == "0":
        return None
    if not choice.isdigit() or not (1 <= int(choice) <= len(records)):
        print("Invalid selection.")
        return None
    return records[int(choice) - 1]

def manage_restaurant_profile(data):
    while True:
        print("\n=== RESTAURANT PROFILE & BRANCHES ===")
        print("1. Set Up Restaurant")
        print("2. View Restaurant Details")
        print("3. Add New Branch Location")
        print("0. Back")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            if data["restaurants"]:
                print("Restaurant profile already exists. Use Option 3 to add branches.")
                continue
            try:
                kra = input("KRA PIN (e.g., P051234567X): ")
                name = input("Business Name: ")
                po_box = input("P.O. Box (e.g., 12345-00100): ")
                location = input("Main Branch Location (e.g., Highridge): ")
                restaurant = Restaurant(kra, name, po_box, location)
                data["restaurants"].append(restaurant)
                save_db(data)
                print(f"Created: {restaurant}")
            except ValueError as err:
                print(f"Error: {err}")

        elif choice == "2":
            print("\n--- RESTAURANT PROFILE ---")
            if not data["restaurants"]:
                print("No restaurant configured yet.")
            else:
                for r in data["restaurants"]:
                    print(r)
            input("\nPress Enter to continue...")

        elif choice == "3":
            if not data["restaurants"]:
                print("Set up your restaurant first (Option 1).")
                continue
            try:
                loc = input("New Branch Location (e.g., Westlands): ")
                added = data["restaurants"][0].add_branch(loc)
                save_db(data)
                print(f"Added: {added}")
            except ValueError as err:
                print(f"Error: {err}")

        elif choice == "0":
            break
        else:
            print("Invalid option.")

def manage_products_and_inventory(data):
    while True:
        print("\n=== PRODUCTS & RESTAURANT INVENTORY ===")
        print("1. Add New Product to Catalog")
        print("2. View All Products")
        print("3. Stock / Restock Product in Restaurant Inventory")
        print("4. View Restaurant Inventory (Low-Stock Alerts)")
        print("0. Back")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            try:
                brand = input("Brand Name (e.g., Mwea Classic): ")
                item_name = input("Item Name (e.g., Pishori Rice): ")
                measurement = float(input("Package Measurement (e.g., 1): "))
                unit = input("Unit (e.g., kg, g, ml, pcs): ")
                category = input("Category (e.g., Grains, Poultry): ")
                unit_price = float(input("Unit Price (KES): "))
                product = Product(brand, item_name, measurement, unit, category, unit_price)
                data["products"].append(product)
                save_db(data)
                print(f"Added: {product}")
            except ValueError as err:
                print(f"Error: {err}")

        elif choice == "2":
            print("\n--- PRODUCT CATALOG ---")
            if not data["products"]:
                print("No products added yet.")
            else:
                for idx, p in enumerate(data["products"], start=1):
                    print(f"{idx}. {p}")
            input("\nPress Enter to continue...")

        elif choice == "3":
            product = select_from_list(data["products"], "Product")
            if not product:
                continue
            try:
                qty = float(input("Quantity to Add: "))
                existing = next(
                    (inv for inv in data["restaurant_inventory"] if inv.item_name == product.item_name),
                    None,
                )
                if existing:
                    existing.restock(qty)
                    print(f"Restocked: {existing}")
                else:
                    reorder = float(input("Reorder Level Threshold (default 5): ") or 5)
                    inv = RestaurantInventory(product.item_name, quantity_in_stock=qty, reorder_level=reorder)
                    data["restaurant_inventory"].append(inv)
                    print(f"Added to inventory: {inv}")
                save_db(data)
            except ValueError as err:
                print(f"Error: {err}")

        elif choice == "4":
            print("\n--- RESTAURANT INVENTORY ---")
            if not data["restaurant_inventory"]:
                print("Inventory is empty.")
            else:
                for idx, inv in enumerate(data["restaurant_inventory"], start=1):
                    print(f"{idx}. {inv}")
            input("\nPress Enter to continue...")

        elif choice == "0":
            break
        else:
            print("Invalid option.")

def manage_recipes_menu_and_orders(data):
    while True:
        print("\n=== RECIPES, MENU ITEMS & KITCHEN ORDERS ===")
        print("1. Create New Recipe")
        print("2. Add Ingredient to Recipe")
        print("3. View All Recipes")
        print("4. Publish Recipe as Menu Item (Set Price & Serving Portions)")
        print("5. View Menu Items")
        print("6. Prepare Kitchen Order (Deducts Stock)")
        print("0. Back")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            try:
                dish = input("Dish Name (e.g., Chicken Pilau): ")
                batch_yield = int(input("Batch Yield (portions per batch, default 1): ") or 1)
                recipe = Recipe(dish, batch_yield=batch_yield)
                data["recipes"].append(recipe)
                save_db(data)
                print(f"Created recipe: {recipe}")
            except ValueError as err:
                print(f"Error: {err}")

        elif choice == "2":
            recipe = select_from_list(data["recipes"], "Recipe")
            if not recipe:
                continue
            product = select_from_list(data["products"], "Ingredient Product")
            if not product:
                continue
            try:
                qty = float(input(f"Quantity of {product.item_name} required per batch: "))
                unit = input(f"Unit of measurement (default {product.unit}): ").strip() or product.unit
                recipe.add_ingredient(product.item_name, qty, unit)
                save_db(data)
                print(f"Updated recipe: {recipe}")
            except ValueError as err:
                print(f"Error: {err}")

        elif choice == "3":
            print("\n--- RECIPES ---")
            if not data["recipes"]:
                print("No recipes created yet.")
            else:
                for idx, rec in enumerate(data["recipes"], start=1):
                    print(f"{idx}. {rec}")
            input("\nPress Enter to continue...")

        elif choice == "4":
            recipe = select_from_list(data["recipes"], "Recipe")
            if not recipe:
                continue
            try:
                price = float(input("Menu Selling Price (KES): "))
                servings = int(input("Serving Portions (default 1): ") or 1)
                menu_item = MenuItem(recipe.recipe_id, recipe.dish_name, price, serving_portions=servings)
                data["menu_items"].append(menu_item)
                save_db(data)
                print(f"Added menu item: {menu_item}")
            except ValueError as err:
                print(f"Error: {err}")

        elif choice == "5":
            print("\n--- MENU ITEMS ---")
            if not data["menu_items"]:
                print("No menu items published yet.")
            else:
                for idx, m in enumerate(data["menu_items"], start=1):
                    print(f"{idx}. {m}")
            input("\nPress Enter to continue...")

        elif choice == "6":
            menu_item = select_from_list(data["menu_items"], "Menu Item to Prepare")
            if not menu_item:
                continue
            try:
                order_qty = int(input("Order Quantity (default 1): ") or 1)
                prepare_order(menu_item, data["recipes"], data["restaurant_inventory"], order_quantity=order_qty)
                save_db(data)
                print(f"Order prepared ({order_qty} order(s))! Stock deducted from inventory.")
            except ValueError as err:
                print(f"Production Error: {err}")

        elif choice == "0":
            break
        else:
            print("Invalid option.")
