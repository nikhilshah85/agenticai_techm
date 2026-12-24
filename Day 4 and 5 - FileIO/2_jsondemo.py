"""This is a demo to learn and understand JSON package with python"""
import json
product = {
    "pId": 101,
    "name": "Laptop",
    "price": 999.99,
    "isInStock": True,
}
print(f"Product Dictionary: {product}")


# Convert the Python dictionary to a JSON string
product_json = json.dumps(product, indent=2)
print(f"Product JSON: {product_json}")

deserialized_product = json.loads(product_json)
print(f"Deserialized Product Dictionary: {deserialized_product['name']}")
