from lib.cli.restaurant_cli import (
    manage_restaurant_profile,
    manage_products_and_inventory,
    manage_recipes_menu_and_orders,
)
from lib.services.db_manager import save_db

def run_recitrak(data):
    while True:
        print("\n==========================================")
        print("     ReciTrak - Restaurant Management")
        print("==========================================")
        print("1. Restaurant Profile & Branches")
        print("2. Products & Restaurant Inventory")
        print("3. Recipes, Menu Items & Kitchen Orders")
        print("0. Exit")
        choice = input("Select an option: ").strip()

        if choice == "1":
            manage_restaurant_profile(data)
        elif choice == "2":
            manage_products_and_inventory(data)
        elif choice == "3":
            manage_recipes_menu_and_orders(data)
        elif choice == "0":
            save_db(data)
            print("Goodbye!")
            break
        else:
            print("Select a Valid Option.")
