"""
for with dict — Loop keys by default, or use .values() / .items() to loop values or (key, value)
pairs.
"""

# Mapping of product names to price in dollars
product_prices = {
    'PC': 1000,
    'Mobile Phone': 200,
    'Tablet': 350,
    'Camera': 700
}

# items() yields (key, value) pairs; unpack into k and v each iteration
for k, v in product_prices.items():
    print(k, v)
