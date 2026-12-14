from restaurant import Restaurant
from menu_item import MenuItem
from restaurant_menu_item import RestaurantMenuItem
from restaurant_inventory import RestaurantInventory
from recipe_manager import RecipeItem
from restaurant_production_manager import prepare_order
from supply_chain import select_from_list
from db_manager import save_db


def manage_restaurants(data):
    while True:
        print("\n=== RESTAURANTS & BRANCHES MENU ===")
        print("1. Register New Restaurant")
        print("2. View All Restaurants")
        print("3. Add Branch to Restaurant")
        print("4. Add Cuisine Type to Restaurant")
        print("5. Delete Restaurant")
        print("0. Back")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            try:
                kra = input("KRA PIN (e.g., P051234567X): ")
                name = input("Business Name: ")
                po_box = input("P.O. Box: ")
                cuisines = [c.strip() for c in input("Cuisine Types (comma-separated): ").split(",")]
                restaurant = Restaurant(kra, name, po_box, cuisines)
                data["restaurants"].append(restaurant)
                save_db(data)
                print(f"Registered: {restaurant}")
            except ValueError as err:
                print(f"Error: {err}")

        elif choice == "2":
            print("\n--- REGISTERED RESTAURANTS ---")
            if not data["restaurants"]:
                print("No restaurants registered yet.")
            else:
                for idx, r in enumerate(data["restaurants"], start=1):
                    print(f"{idx}. {r}")
            input("\nPress Enter to continue...")


        elif choice == "3":
            restaurant = select_from_list(data["restaurants"], "Restaurant")
            if restaurant:
                new_branch = restaurant.add_branch()
                save_db(data)
                print(f"Added {new_branch} to {restaurant.business_name}.")

        elif choice == "4":
            restaurant = select_from_list(data["restaurants"], "Restaurant")
            if restaurant:
                try:
                    cuisine = input("New Cuisine Type: ")
                    restaurant.add_cuisine(cuisine)
                    save_db(data)
                    print(f"Updated cuisines: {restaurant.cuisine_types}")
                except ValueError as err:
                    print(f"Error: {err}")

        elif choice == "5":
            restaurant = select_from_list(data["restaurants"], "Restaurant")
            if restaurant:
                data["restaurants"].remove(restaurant)
                save_db(data)
                print(f"Deleted {restaurant.business_name}.")

        elif choice == "0":
            break
        else:
            print("Invalid option.")


def manage_menus(data):
    while True:
        print("\n=== MENU ITEMS & RESTAURANT PRICING ===")
        print("1. Add Shared Dish to Catalog (MenuItem)")
        print("2. View Shared Dish Catalog")
        print("3. Assign Dish to Restaurant Branch (Set Price & Categories)")
        print("4. View Restaurant Branch Menus")
        print("5. Update Restaurant Menu Item Price")
        print("6. Remove Item from Restaurant Menu")
        print("0. Back")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            try:
                name = input("Dish Name (e.g., Chicken Pilau): ")
                item = MenuItem(name)
                data["menu_items"].append(item)
                save_db(data)
                print(f"Added to catalog: {item}")
            except ValueError as err:
                print(f"Error: {err}")

        elif choice == "2":
            if not data["menu_items"]:
                print("No shared dishes in catalog.")
            for m in data["menu_items"]:
                print(m)

        elif choice == "3":
            restaurant = select_from_list(data["restaurants"], "Restaurant")
            if not restaurant:
                continue
            print(f"Available Branches: {', '.join(restaurant.branches)}")
            branch = input("Branch Name (default Branch 1): ").strip() or "Branch 1"
            if branch not in restaurant.branches:
                print(f"Branch '{branch}' does not exist for {restaurant.business_name}.")
                continue
            dish = select_from_list(data["menu_items"], "Shared Dish")
            if not dish:
                continue
            try:
                price = float(input("Selling Price (KES): "))
                categories = [c.strip() for c in input("Menu Categories (comma-separated): ").split(",")]
                listing = RestaurantMenuItem(restaurant.org_id, dish.item_id, price, categories, branch=branch)
                data["restaurant_menu_items"].append(listing)
                save_db(data)
                print(f"Assigned to menu: {listing}")
            except ValueError as err:
                print(f"Error: {err}")

        elif choice == "4":
            if not data["restaurant_menu_items"]:
                print("No restaurant menu listings yet.")
            dish_names = {m.item_id: m.name for m in data["menu_items"]}
            rest_names = {r.org_id: r.business_name for r in data["restaurants"]}
            for rm in data["restaurant_menu_items"]:
                r_name = rest_names.get(rm.restaurant_id, rm.restaurant_id)
                d_name = dish_names.get(rm.item_id, rm.item_id)
                print(f"[{rm.menu_item_id}] {r_name} ({rm.branch}) -> {d_name} | KES {rm.price:.2f} | {rm.categories}")

        elif choice == "5":
            listing = select_from_list(data["restaurant_menu_items"], "Restaurant Menu Listing")
            if listing:
                try:
                    listing.price = float(input("New Selling Price (KES): "))
                    save_db(data)
                    print(f"Updated price to KES {listing.price:.2f}.")
                except ValueError as err:
                    print(f"Error: {err}")

        elif choice == "6":
            listing = select_from_list(data["restaurant_menu_items"], "Restaurant Menu Listing")
            if listing:
                data["restaurant_menu_items"].remove(listing)
                save_db(data)
                print("Removed menu listing.")

        elif choice == "0":
            break
        else:
            print("Invalid option.")


def manage_kitchen_and_production(data):
    while True:
        print("\n=== BRANCH INVENTORY, RECIPES & KITCHEN PRODUCTION ===")
        print("1. Add / Restock Product in Restaurant Branch Inventory")
        print("2. View Restaurant Branch Inventory (Low-Stock Alerts)")
        print("3. Add Recipe Ingredient to Restaurant Menu Item")
        print("4. View Recipes")
        print("5. Prepare Kitchen Order (Deducts Branch Stock)")
        print("0. Back")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            restaurant = select_from_list(data["restaurants"], "Restaurant")
            if not restaurant:
                continue
            print(f"Available Branches: {', '.join(restaurant.branches)}")
            branch = input("Branch Name (default Branch 1): ").strip() or "Branch 1"
            if branch not in restaurant.branches:
                print(f"Branch '{branch}' does not exist.")
                continue
            product = select_from_list(data["products"], "Product")
            if not product:
                continue
            try:
                qty = float(input("Quantity to Add: "))
                existing = next(
                    (inv for inv in data["restaurant_inventory"]
                     if inv.restaurant_id == restaurant.org_id and inv.branch == branch and inv.product_id == product.product_id),
                    None,
                )
                if existing:
                    existing.restock(qty)
                    print(f"Restocked: {existing}")
                else:
                    reorder = float(input("Reorder Level Threshold (default 5): ") or 5)
                    inv = RestaurantInventory(restaurant.org_id, product.product_id, quantity_in_stock=qty, reorder_level=reorder, branch=branch)
                    data["restaurant_inventory"].append(inv)
                    print(f"Created branch inventory: {inv}")
                save_db(data)
            except ValueError as err:
                print(f"Error: {err}")

        elif choice == "2":
            if not data["restaurant_inventory"]:
                print("No branch inventory recorded.")
            for inv in data["restaurant_inventory"]:
                print(inv)

        elif choice == "3":
            menu_listing = select_from_list(data["restaurant_menu_items"], "Restaurant Menu Item")
            if not menu_listing:
                continue
            product = select_from_list(data["products"], "Ingredient Product")
            if not product:
                continue
            try:
                qty_req = float(input("Quantity Required per Batch: "))
                portion_yield = int(input("Portion Yield per Batch (default 1): ") or 1)
                recipe_item = RecipeItem(menu_listing.menu_item_id, product.product_id, qty_req, portion_yield=portion_yield)
                data["recipe_items"].append(recipe_item)
                save_db(data)
                print(f"Added recipe ingredient: {recipe_item}")
            except ValueError as err:
                print(f"Error: {err}")

        elif choice == "4":
            if not data["recipe_items"]:
                print("No recipe ingredients defined.")
            for rec in data["recipe_items"]:
                print(rec)

        elif choice == "5":
            menu_listing = select_from_list(data["restaurant_menu_items"], "Restaurant Menu Item to Prepare")
            if not menu_listing:
                continue
            try:
                order_qty = int(input("Order Quantity (number of portions, default 1): ") or 1)
                prepare_order(menu_listing, data["recipe_items"], data["restaurant_inventory"], order_quantity=order_qty, portion_size=portion_size)
                save_db(data)
                print(f"Order prepared ({order_qty} x {portion_size} portion)! Branch stock deducted.")
            except ValueError as err:
                print(f"Production Error: {err}")

        elif choice == "0":
            break
        else:
            print("Invalid option.")


def run_active_restaurant_menu(data):
    """Sub-menu for all Active Restaurant & Kitchen operations."""
    while True:
        print("\n--- ACTIVE RESTAURANT MANAGEMENT ---")
        print("1. Manage Restaurants & Branches")
        print("2. Manage Shared Dishes & Branch Menus")
        print("3. Manage Branch Inventory, Recipes & Production")
        print("0. Back to Main Menu")
        choice = input("Select an option: ").strip()

        if choice == "1":
            manage_restaurants(data)
        elif choice == "2":
            manage_menus(data)
        elif choice == "3":
            manage_kitchen_and_production(data)
        elif choice == "0":
            break
        else:
            print("Invalid option.")
