from pathlib import Path
import json

folder = Path("lab_files")
folder.mkdir(exist_ok=True)
path = folder / "notes2.txt"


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

with path.open("x", encoding="utf-8") as file:
    file.writelines("Python file handling \n")
    file.writelines("Hello and welcome to files in python \n")
    name = input("Enter your name")
    lastName = input("Enter last Name")
    city = input("Enter your city")

    file.writelines(name + "\n")
    file.writelines(lastName + "\n")
    file.writelines(city + "\n")
    file.writelines("\n" + product_json)




deserialized_product = json.loads(product_json)
print(f"Deserialized Product Dictionary: {deserialized_product['name']}")


print("Details are written int the file")

# with path.open("r", encoding="utf-8") as file:
#     print(file.read())
# print(path.exists())
