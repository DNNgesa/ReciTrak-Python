import json
from pathlib import Path

from lib.models.restaurant import Restaurant
from lib.models.product import Product
from lib.models.recipe import Recipe
from lib.models.menu_item import MenuItem
from lib.models.restaurant_inventory import RestaurantInventory

DB_PATH = Path(__file__).resolve().parents[2] / "db.json"

def save_db(data):
    """Serializes restaurant domain objects to db.json."""
    serialized = {
        "restaurants": [
            {
                "kra_pin": r.kra_pin,
                "business_name": r.business_name,
                "po_box": r.po_box,
                "branches": r.branches,
            }
            for r in data["restaurants"]
        ],
        "products": [
            {
                "product_id": p.product_id,
                "brand_name": p.brand_name,
                "item_name": p.item_name,
                "measurement": p.measurement,
                "unit": p.unit,
                "category": p.category,
                "unit_price": p.unit_price,
            }
            for p in data["products"]
        ],
        "recipes": [
            {
                "recipe_id": rec.recipe_id,
                "dish_name": rec.dish_name,
                "batch_yield": rec.batch_yield,
                "ingredients": rec.ingredients,
            }
            for rec in data["recipes"]
        ],
        "menu_items": [
            {
                "recipe_id": m.recipe_id,
                "dish_name": m.dish_name,
                "price": m.price,
                "serving_portions": m.serving_portions,
                }
                for m in data["menu_items"]
        ],
        "restaurant_inventory": [
            {
                "item_name": inv.item_name,
                "quantity_in_stock": inv.quantity_in_stock,
                "reorder_level": inv.reorder_level,
            }
            for inv in data["restaurant_inventory"]
        ],
    }

    with DB_PATH.open("w", encoding="utf-8") as file:
        json.dump(serialized, file, indent=2)

def load_db():
    empty_store = {
        "restaurants": [],
        "products": [],
        "recipes": [],
        "menu_items": [],
        "restaurant_inventory": [],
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
                location="",
                branches=r["branches"],
            )
            for r in raw.get("restaurants", [])
        ],
        "products": [
            Product(
                brand_name=p["brand_name"],
                item_name=p["item_name"],
                measurement=p["measurement"],
                unit=p["unit"],
                category=p["category"],
                unit_price=p.get("unit_price", 0.0),
                product_id=p["product_id"],
            )
            for p in raw.get("products", [])
        ],
        "recipes": [
            Recipe(
                dish_name=rec["dish_name"],
                batch_yield=rec.get("batch_yield", 1),
                ingredients=rec.get("ingredients", {}),
                recipe_id=rec["recipe_id"],
            )
            for rec in raw.get("recipes", [])
        ],
        "menu_items": [
            MenuItem(
                recipe_id=m["recipe_id"],
                dish_name=m["dish_name"],
                price=m["price"],
                serving_portions=m.get("serving_portions", 1),
            )
            for m in raw.get("menu_items", [])
        ],
        "restaurant_inventory": [
            RestaurantInventory(
                item_name=inv["item_name"],
                quantity_in_stock=inv["quantity_in_stock"],
                reorder_level=inv["reorder_level"],
            )
            for inv in raw.get("restaurant_inventory", [])
        ],
    }
