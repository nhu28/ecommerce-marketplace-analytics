# Import libraries
import pandas as pd
from pathlib import Path

# Define file path
processed_path = Path("data/processed")

# Load cleaned datasets
sellers = pd.read_parquet(processed_path / "sellers.parquet")

customers = pd.read_parquet(processed_path / "customers.parquet")

orders = pd.read_parquet(processed_path / "orders.parquet")

order_items = pd.read_parquet(processed_path / "order_items.parquet")

payments = pd.read_parquet(processed_path / "payments.parquet")

reviews = pd.read_parquet(processed_path / "reviews.parquet")

products = pd.read_parquet(processed_path / "products.parquet")

geolocation = pd.read_parquet(processed_path / "geolocation.parquet")

category_translation = pd.read_parquet(
    processed_path / "category_translation.parquet"
)

print("All cleaned datasets loaded successfully.")
# Validate row counts

print("\nROW COUNT VALIDATION")

datasets = {
    "Sellers": sellers,
    "Customers": customers,
    "Orders": orders,
    "Order Items": order_items,
    "Payments": payments,
    "Reviews": reviews,
    "Products": products,
    "Geolocation": geolocation,
    "Category Translation": category_translation
}

for name, df in datasets.items():
    print(f"{name}: {len(df):,} rows")

# Validate primary keys

print("\nPRIMARY KEY VALIDATION")

primary_keys = {
    "Sellers": ["seller_id"],
    "Customers": ["customer_id"],
    "Orders": ["order_id"],
    "Order Items": ["order_id", "order_item_id"],
    "Payments": ["order_id", "payment_sequential"],
    "Reviews": ["review_id", "order_id"],
    "Products": ["product_id"],
    "Geolocation": ["geolocation_zip_code_prefix"],
    "Category Translation": ["product_category_name"]
}

for name, keys in primary_keys.items():

    df = datasets[name]

    missing = df[keys].isna().any(axis=1).sum()

    duplicates = df.duplicated(subset=keys).sum()

    status = "PASS" if missing == 0 and duplicates == 0 else "FAIL"

    print(
        f"{name}: "
        f"Missing = {missing}, "
        f"Duplicates = {duplicates}, "
        f"Status = {status}"
    )

# Validate foreign keys

print("\nFOREIGN KEY VALIDATION")

foreign_keys = [
    ("Orders", "customer_id", "Customers", "customer_id"),
    ("Order Items", "order_id", "Orders", "order_id"),
    ("Order Items", "product_id", "Products", "product_id"),
    ("Order Items", "seller_id", "Sellers", "seller_id"),
    ("Payments", "order_id", "Orders", "order_id"),
    ("Reviews", "order_id", "Orders", "order_id"),
    ("Products", "product_category_name",
     "Category Translation", "product_category_name"),
    ("Customers", "customer_zip_code_prefix",
     "Geolocation", "geolocation_zip_code_prefix"),
    ("Sellers", "seller_zip_code_prefix",
     "Geolocation", "geolocation_zip_code_prefix")
]

for child, fk, parent, pk in foreign_keys:

    child_df = datasets[child]
    parent_df = datasets[parent]

    missing = child_df[fk].isna().sum()

    invalid = (
        child_df[fk].notna() &
        ~child_df[fk].isin(parent_df[pk])
    ).sum()

    print(
        f"{child}.{fk} -> {parent}.{pk}: "
        f"Missing = {missing}, "
        f"Invalid = {invalid}"
    )
# Inspect data types

print("\nDATA TYPE VALIDATION")

for name, df in datasets.items():

    print(f"\n{name}:")

    print(df.dtypes)

# Validate missing values

print("\nMISSING VALUE VALIDATION")

for name, df in datasets.items():

    print(f"\n{name}:")

    missing_count = df.isna().sum()

    missing_percentage = (
        df.isna().mean() * 100
    ).round(2)

    missing_summary = pd.DataFrame({
        "Missing Count": missing_count,
        "Missing Percentage": missing_percentage
    })

    print(missing_summary)

# Validate business rules

print("\nBUSINESS RULES VALIDATION")

business_rules = {
    "Negative product prices":
        (order_items["price"] < 0).sum(),

    "Negative freight values":
        (order_items["freight_value"] < 0).sum(),

    "Negative payment values":
        (payments["payment_value"] < 0).sum(),

    "Invalid review scores":
        (~reviews["review_score"].between(1, 5)).sum(),

    "Delivery before purchase":
        (
            orders["order_delivered_customer_date"] <
            orders["order_purchase_timestamp"]
        ).sum(),

    "Approval before purchase":
        (
            orders["order_approved_at"] <
            orders["order_purchase_timestamp"]
        ).sum(),

    "Estimated delivery before purchase":
        (
            orders["order_estimated_delivery_date"] <
            orders["order_purchase_timestamp"]
        ).sum()
}

for rule, count in business_rules.items():

    status = "PASS" if count == 0 else "WARNING"

    print(f"{rule}: {count}, Status = {status}")

# Validate join cardinality

print("\nJOIN CARDINALITY VALIDATION")

for child, fk, parent, pk in foreign_keys:

    child_df = datasets[child]
    parent_df = datasets[parent]

    child_unique = child_df[fk].is_unique
    parent_unique = parent_df[pk].is_unique

    if child_unique and parent_unique:
        cardinality = "One-to-One (1:1)"

    elif not child_unique and parent_unique:
        cardinality = "Many-to-One (N:1)"

    elif child_unique and not parent_unique:
        cardinality = "One-to-Many (1:N)"

    else:
        cardinality = "Many-to-Many (N:M)"

    print(
        f"{child}.{fk} -> {parent}.{pk}: "
        f"{cardinality}"
    )
child_unique = child_df[fk].is_unique
parent_unique = parent_df[pk].is_unique

# Financial reconciliation

print("\nFINANCIAL RECONCILIATION")

# Calculate expected payment per order
order_financials = (
    order_items.groupby("order_id", as_index=False)
    .agg(
        total_price=("price", "sum"),
        total_freight=("freight_value", "sum")
    )
)

order_financials["expected_payment"] = (
    order_financials["total_price"] +
    order_financials["total_freight"]
)

# Calculate actual payment per order
payment_financials = (
    payments.groupby("order_id", as_index=False)
    .agg(
        actual_payment=("payment_value", "sum")
    )
)

# Merge financial records
reconciliation = order_financials.merge(
    payment_financials,
    on="order_id",
    how="outer",
    validate="one_to_one",
    indicator=True
)

# Calculate payment differences
reconciliation["difference"] = (
    reconciliation["actual_payment"] -
    reconciliation["expected_payment"]
).round(2)

matched = reconciliation["_merge"] == "both"

discrepancies = reconciliation[
    matched &
    (reconciliation["difference"].abs() > 0.01)
]

print("Orders with item records:", len(order_financials))
print("Orders with payment records:", len(payment_financials))
print("Matched orders:", matched.sum())

print(
    "Orders without payments:",
    (reconciliation["_merge"] == "left_only").sum()
)

print(
    "Payments without order items:",
    (reconciliation["_merge"] == "right_only").sum()
)

print("Financial discrepancies:", len(discrepancies))

print("\nTotal product value:")
print(round(order_items["price"].sum(), 2))

print("\nTotal freight value:")
print(round(order_items["freight_value"].sum(), 2))

print("\nTotal payment value:")
print(round(payments["payment_value"].sum(), 2))

print("\nSample discrepancies:")
print(discrepancies.head(10))

# Investigate financial discrepancies

print("\nFINANCIAL DISCREPANCY INVESTIGATION")

reconciliation_details = reconciliation.merge(
    orders[["order_id", "order_status"]],
    on="order_id",
    how="left",
    validate="one_to_one"
)

print("\nOrders without payments by status:")
print(
    reconciliation_details.loc[
        reconciliation_details["_merge"] == "left_only",
        "order_status"
    ].value_counts()
)

print("\nPayments without order items by status:")
print(
    reconciliation_details.loc[
        reconciliation_details["_merge"] == "right_only",
        "order_status"
    ].value_counts()
)

print("\nFinancial discrepancies by order status:")
print(
    reconciliation_details.loc[
        (reconciliation_details["_merge"] == "both") &
        (reconciliation_details["difference"].abs() > 0.01),
        "order_status"
    ].value_counts()
)