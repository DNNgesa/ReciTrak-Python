from supply_chain import run_supply_chain_menu
from active_restaurant import run_active_restaurant_menu
from db_manager import save_db


def run_recitrak(data):
    while True:
        print("\n==========================================")
        print("                 ReciTrak")
        print("==========================================")
        print("1. Restaurant Operations (Restaurants, Menus, Recipes & Kitchen)")
        print("2. Supply Chain Operations (Suppliers, Depots & Wholesale Products)")
        print("0. Exit")
        choice = input("Select an option: ").strip()

        if choice == "1":
            run_active_restaurant_menu(data)
        elif choice == "2":
            run_supply_chain_menu(data)
        elif choice == "0":
            save_db(data)
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 0, 1, or 2.")
