import csv


def process_product_data(raw_data):
    """
    Process product data by applying a 10% discount
    and formatting product titles.
    """
    processed_list = []

    for item in raw_data:
        price = item.get("price", 0)

        if price > 0:
            title = item.get("title", "").strip().title()

            processed_list.append(
                {
                    "id": item.get("id"),
                    "title": title,
                    "original_price_eur": price,
                    "discount_price_eur": round(price * 0.9, 2),
                    "in_stock": item.get("in_stock", True),
                }
            )

    return processed_list


def export_to_csv(data, filename="products_export.csv"):
    """
    Export processed product data to a CSV file.
    """
    if not data:
        print("No data available for export.")
        return

    fieldnames = data[0].keys()

    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)

    print(f"Successfully exported {len(data)} products to '{filename}'.")


if __name__ == "__main__":
    sample_data = [
        {
            "id": 101,
            "title": "  laptop lenovo thinkpad ",
            "price": 850.00,
            "in_stock": True,
        },
        {
            "id": 102,
            "title": "monitor dell 27 inch ",
            "price": 220.50,
            "in_stock": True,
        },
        {
            "id": 103,
            "title": "mehanička tastatura ",
            "price": 65.00,
            "in_stock": False,
        },
    ]

    processed_products = process_product_data(sample_data)
    export_to_csv(processed_products)
