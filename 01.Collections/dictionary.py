product = {
    "Name": "white Tea",
    "Price": 123.5,
    "Quantity": 50
}

print(product["Name"])
print(product["Price"])
print(product["Quantity"])

product["Name"] = "Black Tea"
product["Description"] = """a type of tea
    that is more oxidized than
    oolong, green and white tea"""

for key in product:
    print(key,' - ',product[key])

print("----------------------------------")

for key, value in product.items():
    print(f"{key} -> {value}")