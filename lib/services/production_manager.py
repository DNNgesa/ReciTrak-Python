from lib.utils.validators import validate_greaterthan_zero

def prepare_order(menu_item, recipes, inventory_items, order_quantity=1):
    if isinstance(order_quantity, bool) or not isinstance(order_quantity, int):
        raise ValueError("Order quantity must be a whole number.")
    validate_greaterthan_zero(order_quantity, "Order quantity")

    recipe = next((r for r in recipes if r.recipe_id == menu_item.recipe_id), None)
    if recipe is None:
        raise ValueError(f"No recipe found for Recipe ID: {menu_item.recipe_id}.")
    if not recipe.ingredients:
        raise ValueError(f"Recipe '{recipe.dish_name}' has no ingredients configured.")

    inventory_lookup = {inv.item_name: inv for inv in inventory_items}
    total_portions = menu_item.serving_portions * order_quantity

    for item_name, details in recipe.ingredients.items():
        per_portion_qty = details["quantity"] / recipe.batch_yield
        needed_qty = round(per_portion_qty * total_portions, 4)
        inv_record = inventory_lookup.get(item_name)
        if inv_record is None or inv_record.quantity_in_stock < needed_qty:
            raise ValueError(f"Insufficient stock for {item_name}.")

    for item_name, details in recipe.ingredients.items():
        per_portion_qty = details["quantity"] / recipe.batch_yield
        needed_qty = round(per_portion_qty * total_portions, 4)
        inventory_lookup[item_name].consume(needed_qty)
