import json
import os

def read_json_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.loads(f.read())

data = read_json_file(r"C:\Users\aryan.patil\Desktop\Web Scraping\lululemon.json")

list_of_results = []

for i in data.get("hasVariant", []):
    result = {}

    result["url"] = i.get("url", "")
    result["sku"] = i.get("sku", "")
    result["name"] = i.get("name", "")
    result["colour"] = i.get("color", "")
    result["size"] = i.get("size", "")
    result["image"] = i.get("image", "")
    result["other_image"] = ""

    for offer in i.get("offers", []):
        other_image = offer.get("image", "")
        if other_image:
            result["other_image"] = other_image
            break

    result["price"] = ""

    for offer in i.get("offers", []):
        product_price = offer.get("price", "")
        if product_price:
            result["price"] = product_price
            break

    list_of_results.append(result)

# Save output to a JSON file
output_file = r"C:\Users\aryan.patil\Desktop\Web Scraping\lululemonoutput.json"

with open(output_file, "w", encoding="utf-8") as f:
    json.dump(list_of_results, f, indent=4, ensure_ascii=False)

print(f"Output saved successfully to: {output_file}")