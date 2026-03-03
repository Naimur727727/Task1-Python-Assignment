
inventory = {
    "P1": ("Pen", 10, 50),
    "P2": ("Notebook", 50, 20),
    "P3": ("Bag", 500, 10)
}

sold_items = [
    ("P1", 5),
    ("P2", 10),
    ("P3", 2)
]

def update_stock(inventory_dict, sales_list):
    updated_inventory = {}

    for product_id, details in inventory_dict.items():
        name, price, stock = details

        # Check if product was sold
        for sold_id, quantity in sales_list:
            if product_id == sold_id:
                stock -= quantity
        updated_inventory[product_id] = (name, price, stock)
    return updated_inventory


def find_lowest_stock(inventory_dict):
    lowest_product = min(inventory_dict, key=lambda x: inventory_dict[x][2])
    return lowest_product

updated_inventory = update_stock(inventory, sold_items)
lowest_stock_product = find_lowest_stock(updated_inventory)

print("Updated Inventory:", updated_inventory)
print("Product with Lowest Stock:", lowest_stock_product)
