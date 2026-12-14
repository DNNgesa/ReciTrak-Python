import json
from pathlib import Path

from restaurant import Restaurant
from supplier import Supplier
from menu_item import MenuItem
from restaurant_menu_item import RestaurantMenuItem
from product import Product
from supplier_product import SupplierProduct
from restaurant_inventory import RestaurantInventory
from recipe_manager import RecipeItem

DB_PATH = Path(__file__).resolve().parent / "db.json"

def save_db(data):
    serialized = {
        "restaurants": [
            {
                "org_id": r.org_id,
                "kra_pin": r.kra_pin,
                "business_name": r.business_name,
                "po_box": r.po_box,
                "cuisine_types": r.cuisine_types,
                "branches": r.branches,
            }
            for r in data["restaurants"]
        ],
        "suppliers": [
            {
                "org_id": s.org_id,
                "kra_pin": s.kra_pin,
                "business_name": s.business_name,
                "po_box": s.po_box,
                "supply_categories": s.supply_categories,
                "lead_time_hours": s.lead_time_hours,
                "depot": s.depot,
            }
            for s in data["suppliers"]
        ],
        "menu_items": [
            {
                "item_id": m.item_id,
                "name": m.name,
            }
            for m in data["menu_items"]
        ],
        "restaurant_menu_items": [
            {
                "menu_item_id": rm.menu_item_id,
                "restaurant_id": rm.restaurant_id,
                "item_id": rm.item_id,
                "branch": rm.branch,
                "price": rm.price,
                "categories": rm.categories,
            }
            for rm in data["restaurant_menu_items"]
        ],
        "products": [
            {
                "product_id": p.product_id,
                "brand_name": p.brand_name,
                "item_name": p.item_name,
                "measurement": p.measurement,
                "unit": p.unit,
                "category": p.category,
            }
            for p in data["products"]
        ],
        "supplier_products": [
            {
                "supplier_id": sp.supplier_id,
                "product_id": sp.product_id,
                "depot": sp.depot,
                "price": sp.price,
                "quantity_in_stock": sp.quantity_in_stock,
            }
            for sp in data["supplier_products"]
        ],
        "restaurant_inventory": [
            {
                "restaurant_id": inv.restaurant_id,
                "product_id": inv.product_id,
                "branch": inv.branch,
                "quantity_in_stock": inv.quantity_in_stock,
                "reorder_level": inv.reorder_level,
            }
            for inv in data["restaurant_inventory"]
        ],
        "recipe_items": [
            {
                "menu_item_id": rec.menu_item_id,
                "product_id": rec.product_id,
                "quantity_required": rec.quantity_required,
                "portion_yield": rec.portion_yield,
            }
            for rec in data["recipe_items"]
        ],
    }

    with DB_PATH.open("w", encoding="utf-8") as file:
        json.dump(serialized, file, indent=2)

def load_db():
    empty_store = {
        "restaurants": [],
        "suppliers": [],
        "menu_items": [],
        "restaurant_menu_items": [],
        "products": [],
        "supplier_products": [],
        "restaurant_inventory": [],
        "recipe_items": [],
    }

    if not DB_PATH.exists():
        save_db(empty_store)
        return empty_store

    with DB_PATH.open("r", encoding="utf-8") as file:
        raw = json.load(file)

    return {
        "restaurants": [
            Restaurant(
                kra_pin=r["kra_pin"],
                business_name=r["business_name"],
                po_box=r["po_box"],
                cuisine_types=r["cuisine_types"],
                branches=r["branches"],
                org_id=r["org_id"],
            )
            for r in raw.get("restaurants", [])
        ],
        "suppliers": [
            Supplier(
                kra_pin=s["kra_pin"],
                business_name=s["business_name"],
                po_box=s["po_box"],
                supply_categories=s["supply_categories"],
                lead_time_hours=s["lead_time_hours"],
                depot=s["depot"],
                org_id=s["org_id"],
            )
            for s in raw.get("suppliers", [])
        ],
        "menu_items": [
            MenuItem(name=m["name"], item_id=m["item_id"])
            for m in raw.get("menu_items", [])
        ],
        "restaurant_menu_items": [
            RestaurantMenuItem(
                restaurant_id=rm["restaurant_id"],
                item_id=rm["item_id"],
                price=rm["price"],
                categories=rm["categories"],
                branch=rm["branch"],
                menu_item_id=rm["menu_item_id"],
            )
            for rm in raw.get("restaurant_menu_items", [])
        ],
        "products": [
            Product(
                brand_name=p["brand_name"],
                item_name=p["item_name"],
                measurement=p["measurement"],
                unit=p["unit"],
                category=p["category"],
                product_id=p["product_id"],
            )
            for p in raw.get("products", [])
        ],
        "supplier_products": [
            SupplierProduct(
                supplier_id=sp["supplier_id"],
                product_id=sp["product_id"],
                price=sp["price"],
                quantity_in_stock=sp["quantity_in_stock"],
                depot=sp["depot"],
            )
            for sp in raw.get("supplier_products", [])
        ],
        "restaurant_inventory": [
            RestaurantInventory(
                restaurant_id=inv["restaurant_id"],
                product_id=inv["product_id"],
                quantity_in_stock=inv["quantity_in_stock"],
                reorder_level=inv["reorder_level"],
                branch=inv["branch"],
            )
            for inv in raw.get("restaurant_inventory", [])
        ],
        "recipe_items": [
            RecipeItem(
                menu_item_id=rec["menu_item_id"],
                product_id=rec["product_id"],
                quantity_required=rec["quantity_required"],
                portion_yield=rec.get("portion_yield", 1),
            )
            for rec in raw.get("recipe_items", [])
        ],
    }
