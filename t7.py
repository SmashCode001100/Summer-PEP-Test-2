# Write a complete program that does all of the following: 
# a) Create a list of at least 6 product dictionaries, each with: name, price, category, quantity b) Write a generator function low_stock(products, threshold=5) that yields products where quantity < threshold c) Write a generator function expensive_items(products, min_price=1000) that yields products above the given price d) Use list comprehension to create a list of product names in UPPERCASE for a given category e) Use map() and lambda to apply a 10% price increase to all products f) Use filter() and lambda to show only products with quantity > 0 (in-stock items) g) Write a function search_product(name, **kwargs) that searches by name and accepts optional filters (category, max_price) as keyword arguments. Raise a custom exception ProductNotFoundError if no match is found. h) Save the final updated inventory to 'inventory.json'. Read it back using read() and print total character count of the file. [40 marks] 

import json
# a) List of products
products = [
    {"name": "Laptop", "price": 50000, "category": "Electronics", "quantity": 4},
    {"name": "Mouse", "price": 500, "category": "Electronics", "quantity": 10},
    {"name": "Chair", "price": 1500, "category": "Furniture", "quantity": 2},
    {"name": "Table", "price": 3000, "category": "Furniture", "quantity": 6},
    {"name": "Book", "price": 400, "category": "Education", "quantity": 0},
    {"name": "Phone", "price": 25000, "category": "Electronics", "quantity": 3}
]

# b) Generator for low stock
def low_stock(products, threshold=5):
    for product in products:
        if product["quantity"] < threshold:
            yield product

print("Low Stock Products:")
for p in low_stock(products):
    print(p)

# c) Generator for expensive items
def expensive_items(products, min_price=1000):
    for product in products:
        if product["price"] > min_price:
            yield product

print("\nExpensive Products:")
for p in expensive_items(products):
    print(p)

# d) List comprehension (uppercase names for a category)
category = "Electronics"
uppercase_names = [p["name"].upper() for p in products if p["category"] == category]

print("\nUppercase Product Names:")
print(uppercase_names)

# e) map() + lambda (10% price increase)
updated_products = list(map(lambda p: {
    "name": p["name"],
    "price": round(p["price"] * 1.10, 2),
    "category": p["category"],
    "quantity": p["quantity"]
}, products))

print("\nUpdated Prices:")
for p in updated_products:
    print(p)

# f) filter() + lambda (in-stock products)
in_stock = list(filter(lambda p: p["quantity"] > 0, updated_products))

print("\nIn-stock Products:")
for p in in_stock:
    print(p)


# h) Save to JSON
with open("inventory.json", "w") as file:
    json.dump(updated_products, file, indent=4)

with open("inventory.json", "r") as file:
    data = file.read()
    print("\nTotal Characters in File:", len(data))  


