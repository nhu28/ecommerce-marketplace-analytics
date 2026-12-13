# Olist E-Commerce Data Modeling

# Step 1: Define data grain

data_grain = {
    "Sellers": "One row per seller",

    "Customers": "One row per order-specific customer ID",

    "Orders": "One row per order",

    "Order Items": "One row per item within an order",

    "Payments": "One row per payment record within an order",

    "Reviews": "One row per review-order combination",

    "Products": "One row per product",

    "Geolocation": "One row per ZIP code prefix",

    "Category Translation": "One row per product category"
}

print("\nDATA GRAIN DEFINITION")

for table, grain in data_grain.items():
    print(f"{table}: {grain}")
# Step 2: Identify fact and dimension tables

fact_tables = {
    "Orders": "Order transactions",
    "Order Items": "Product sales and freight values",
    "Payments": "Payment transactions",
    "Reviews": "Customer review events"
}

dimension_tables = {
    "Customers": "Customer information",
    "Sellers": "Seller information",
    "Products": "Product attributes",
    "Geolocation": "Geographic information",
    "Category Translation": "Product category lookup"
}

print("\nFACT TABLES")

for table, description in fact_tables.items():
    print(f"{table}: {description}")

print("\nDIMENSION TABLES")

for table, description in dimension_tables.items():
    print(f"{table}: {description}")

# Step 3: Define table relationships

relationships = [
    ("Orders", "customer_id",
     "Customers", "customer_id", "1:1"),

    ("Order Items", "order_id",
     "Orders", "order_id", "N:1"),

    ("Order Items", "product_id",
     "Products", "product_id", "N:1"),

    ("Order Items", "seller_id",
     "Sellers", "seller_id", "N:1"),

    ("Payments", "order_id",
     "Orders", "order_id", "N:1"),

    ("Reviews", "order_id",
     "Orders", "order_id", "N:1"),

    ("Products", "product_category_name",
     "Category Translation", "product_category_name", "N:1"),

    ("Customers", "customer_zip_code_prefix",
     "Geolocation", "geolocation_zip_code_prefix", "N:1"),

    ("Sellers", "seller_zip_code_prefix",
     "Geolocation", "geolocation_zip_code_prefix", "N:1")
]

print("\nTABLE RELATIONSHIPS")

for child, fk, parent, pk, cardinality in relationships:
    print(
        f"{child}.{fk} -> "
        f"{parent}.{pk}: {cardinality}"
    )

# Step 5: Define join strategy

join_strategy = [
    ("Orders", "Customers", "customer_id",
     "LEFT JOIN"),

    ("Order Items", "Orders", "order_id",
     "LEFT JOIN"),

    ("Order Items", "Products", "product_id",
     "LEFT JOIN"),

    ("Order Items", "Sellers", "seller_id",
     "LEFT JOIN"),

    ("Payments", "Orders", "order_id",
     "LEFT JOIN"),

    ("Reviews", "Orders", "order_id",
     "LEFT JOIN"),

    ("Products", "Category Translation",
     "product_category_name", "LEFT JOIN"),

    ("Customers", "Geolocation",
     "customer_zip_code_prefix = geolocation_zip_code_prefix",
     "LEFT JOIN"),

    ("Sellers", "Geolocation",
     "seller_zip_code_prefix = geolocation_zip_code_prefix",
     "LEFT JOIN")
]

print("\nJOIN STRATEGY")

for base, target, key, join_type in join_strategy:
    print(
        f"{base} -> {target} | "
        f"Key: {key} | "
        f"Type: {join_type}"
    )