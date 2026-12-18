import csv

def check_reorder_items(filename="inventory_data.csv"):
    print("Items Needing Reordering:")
    print("-" * 40)
    with open(filename, mode="r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        for row in reader:
            product_id = row.get("product_id", "").strip()
            category = row.get("category", "").strip()
            try:
                stock_level = float(row.get("stock_level", ""))
                reorder_threshold = float(row.get("reorder_threshold", ""))
            except ValueError:
                continue
            if stock_level < 0:
                continue
            if stock_level < reorder_threshold:
                print(f"Product ID: {product_id} | Category: {category}")

check_reorder_items()
