from supplier import Supplier
from product import Product
from supplier_product import SupplierProduct
from db_manager import save_db


def select_from_list(records, label):
    """Shared helper to display numbered records and return the chosen object."""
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


def manage_suppliers(data):
    while True:
        print("\n=== SUPPLIERS & DEPOTS MENU ===")
        print("1. Register New Supplier")
        print("2. View All Suppliers")
        print("3. Add Depot to Supplier")
        print("4. Add Supply Category to Supplier")
        print("5. Update Supplier Lead Time (Hours)")
        print("6. Delete Supplier")
        print("0. Back")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            try:
                kra = input("KRA PIN (e.g., P059876543Z): ")
                name = input("Business Name: ")
                po_box = input("P.O. Box: ")
                categories = [c.strip() for c in input("Supply Categories (comma-separated): ").split(",")]
                lead_time = int(input("Delivery Lead Time (hours, default 24): ") or 24)
                supplier = Supplier(kra, name, po_box, categories, lead_time_hours=lead_time)
                data["suppliers"].append(supplier)
                save_db(data)
                print(f"Registered: {supplier}")
            except ValueError as err:
                print(f"Error: {err}")

        elif choice == "2":
            print("\n--- REGISTERED SUPPLIERS ---")
            if not data["suppliers"]:
                print("No suppliers registered yet.")
            else:
                for idx, s in enumerate(data["suppliers"], start=1):
                    print(f"{idx}. {s}")
            input("\nPress Enter to continue...")


        elif choice == "3":
            supplier = select_from_list(data["suppliers"], "Supplier")
            if supplier:
                new_depot = supplier.add_depot()
                save_db(data)
                print(f"Added {new_depot} to {supplier.business_name}.")

        elif choice == "4":
            supplier = select_from_list(data["suppliers"], "Supplier")
            if supplier:
                try:
                    category = input("New Supply Category: ")
                    supplier.add_category(category)
                    save_db(data)
                    print(f"Updated categories: {supplier.supply_categories}")
                except ValueError as err:
                    print(f"Error: {err}")

        elif choice == "5":
            supplier = select_from_list(data["suppliers"], "Supplier")
            if supplier:
                try:
                    hours = int(input("New Lead Time (hours): "))
                    supplier.lead_time_hours = hours
                    save_db(data)
                    print(f"Updated lead time to {supplier.lead_time_hours} hr(s).")
                except ValueError as err:
                    print(f"Error: {err}")

        elif choice == "6":
            supplier = select_from_list(data["suppliers"], "Supplier")
            if supplier:
                data["suppliers"].remove(supplier)
                save_db(data)
                print(f"Deleted {supplier.business_name}.")

        elif choice == "0":
            break
        else:
            print("Invalid option.")


def manage_products_and_depots(data):
    while True:
        print("\n=== PRODUCTS & SUPPLIER DEPOT STOCK ===")
        print("1. Add Shared Product to Catalog")
        print("2. View Shared Product Catalog")
        print("3. Stock Product at Supplier Depot (Set Price & Stock)")
        print("4. View Supplier Depot Inventory")
        print("5. Update Depot Stock / Price")
        print("0. Back")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            try:
                brand = input("Brand Name (e.g., Brookside): ")
                item_name = input("Product Name (e.g., Fresh Milk): ")
                measurement = float(input("Measurement (e.g., 500): "))
                unit = input("Unit (e.g., ml, kg, g, pcs): ")
                category = input("Category (e.g., Dairy, Produce): ")
                product = Product(brand, item_name, measurement, unit, category)
                data["products"].append(product)
                save_db(data)
                print(f"Added product: {product}")
            except ValueError as err:
                print(f"Error: {err}")

        elif choice == "2":
            if not data["products"]:
                print("No products in catalog.")
            for p in data["products"]:
                print(p)

        elif choice == "3":
            supplier = select_from_list(data["suppliers"], "Supplier")
            if not supplier:
                continue
            print(f"Available Depots: {', '.join(supplier.depot)}")
            depot = input("Depot Name (default Depot 1): ").strip() or "Depot 1"
            if depot not in supplier.depot:
                print(f"Depot '{depot}' does not exist for {supplier.business_name}.")
                continue
            product = select_from_list(data["products"], "Product")
            if not product:
                continue
            try:
                price = float(input("Wholesale Price (KES): "))
                qty = int(input("Initial Stock Quantity: "))
                listing = SupplierProduct(supplier.org_id, product.product_id, price, quantity_in_stock=qty, depot=depot)
                data["supplier_products"].append(listing)
                save_db(data)
                print(f"Stocked at depot: {listing}")
            except ValueError as err:
                print(f"Error: {err}")

        elif choice == "4":
            if not data["supplier_products"]:
                print("No supplier depot inventory recorded.")
            sup_names = {s.org_id: s.business_name for s in data["suppliers"]}
            prod_names = {p.product_id: f"{p.brand_name} {p.item_name} ({p.measurement}{p.unit})" for p in data["products"]}
            for sp in data["supplier_products"]:
                s_name = sup_names.get(sp.supplier_id, sp.supplier_id)
                p_name = prod_names.get(sp.product_id, sp.product_id)
                print(f"{s_name} ({sp.depot}) -> {p_name} | KES {sp.price:.2f} | Stock: {sp.quantity_in_stock}")

        elif choice == "5":
            listing = select_from_list(data["supplier_products"], "Supplier Depot Listing")
            if listing:
                try:
                    listing.price = float(input("New Wholesale Price (KES): "))
                    listing.quantity_in_stock = int(input("New Stock Quantity: "))
                    save_db(data)
                    print("Updated depot listing.")
                except ValueError as err:
                    print(f"Error: {err}")

        elif choice == "0":
            break
        else:
            print("Invalid option.")


def run_supply_chain_menu(data):
    """Sub-menu for all Supply Chain operations."""
    while True:
        print("\n--- SUPPLY CHAIN MANAGEMENT ---")
        print("1. Manage Suppliers & Depots")
        print("2. Manage Products & Depot Stock")
        print("0. Back to Main Menu")
        choice = input("Select an option: ").strip()

        if choice == "1":
            manage_suppliers(data)
        elif choice == "2":
            manage_products_and_depots(data)
        elif choice == "0":
            break
        else:
            print("Invalid option.")
