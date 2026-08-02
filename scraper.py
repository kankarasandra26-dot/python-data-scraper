import csv
import json

def process_product_data(raw_data):
    processed_list = []
    for item in raw_data:
        if item.get("price", 0) > 0:
            discounted_price = round(item["price"] * 0.9, 2)
            processed_list.append({
                "id": item.get("id"),
                "title": item.get("title").strip().title(),
                "original_price_eur": item.get("price"),
                "discount_price_eur": discounted_price,
                "in_stock": item.get("in_stock", True)
            })
    return processed_list

def export_to_csv(data, filename="products_export.csv"):
    if not data:
        print("Nema podataka za izvoz.")
        return
    
    fieldnames = data[0].keys()
    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)
    print(f"Uspješno izvezeno {len(data)} stavki u fajl '{filename}'.")

if __name__ == "__main__":
    sample_data = [
        {"id": 101, "title": "  laptop lenovo thinkpad ", "price": 850.00, "in_stock": True},
        {"id": 102, "title": "monitor dell 27 inch ", "price": 220.50, "in_stock": True},
        {"id": 103, "title": "mehanička tastatura ", "price": 65.00, "in_stock": False},
    ]
    
    results = process_product_data(sample_data)
    export_to_csv(results)
