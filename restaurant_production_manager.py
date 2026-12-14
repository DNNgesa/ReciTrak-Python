def prepare_order(restaurant_menu_item, recipe_items, branch_inventory, order_quantity=1, portion_size=1.0):
    """Scales bulk or single-serving recipes per portion and deducts stock from that branch's inventory."""
    if isinstance(order_quantity, bool) or not isinstance(order_quantity, int) or order_quantity <= 0:
        raise ValueError("Order quantity cannot be zero or negative.")
    if isinstance(portion_size, bool) or not isinstance(portion_size, (int, float)) or portion_size <= 0:
        raise ValueError("Portion size multiplier must be greater than zero (e.g., 0.5, 1.0, 1.5).")

    dish_recipe = [
        item for item in recipe_items
        if item.menu_item_id == restaurant_menu_item.menu_item_id
    ]
    if not dish_recipe:
        raise ValueError("No recipe ingredients found for this dish.")

    inventory_lookup = {
        inv.product_id: inv
        for inv in branch_inventory
        if inv.restaurant_id == restaurant_menu_item.restaurant_id
        and inv.branch == restaurant_menu_item.branch
    }

    for recipe_entry in dish_recipe:
        per_portion_qty = recipe_entry.quantity_required / recipe_entry.portion_yield
        needed_qty = round(per_portion_qty * order_quantity * portion_size, 4)
        inv_record = inventory_lookup.get(recipe_entry.product_id)
        if inv_record is None or inv_record.quantity_in_stock < needed_qty:
            raise ValueError(f"Insufficient stock for this dish: {recipe_entry.product_id}.")

    for recipe_entry in dish_recipe:
        per_portion_qty = recipe_entry.quantity_required / recipe_entry.portion_yield
        needed_qty = round(per_portion_qty * order_quantity * portion_size, 4)
        inventory_lookup[recipe_entry.product_id].consume(needed_qty)
