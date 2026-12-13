# Import libraries
import pandas as pd
# Define file paths
from pathlib import Path

raw_path = Path("data/raw")
processed_path = Path("data/processed")

processed_path.mkdir(parents=True, exist_ok=True)

# Load datasets
sellers = pd.read_csv(raw_path / "olist_sellers_dataset.csv")

customers = pd.read_csv(raw_path / "olist_customers_dataset.csv")

orders = pd.read_csv(raw_path / "olist_orders_dataset.csv")

order_items = pd.read_csv(raw_path / "olist_order_items_dataset.csv")

payments = pd.read_csv(raw_path / "olist_order_payments_dataset.csv")

reviews = pd.read_csv(raw_path / "olist_order_reviews_dataset.csv")

products = pd.read_csv(raw_path / "olist_products_dataset.csv")

geolocation = pd.read_csv(raw_path / "olist_geolocation_dataset.csv")

category_translation = pd.read_csv(
    raw_path / "product_category_name_translation.csv"
)

# Clean olist_seller_dataset
sellers["seller_zip_code_prefix"] =  (sellers["seller_zip_code_prefix"].astype("string").str.zfill(5))
sellers["seller_city"] = (sellers["seller_city"].str.strip().str.lower())
sellers["seller_state"] = (sellers["seller_state"].str.strip().str.upper())

print("Missing seller IDs:")
print(sellers["seller_id"].isna().sum())

print("Duplicate seller IDs:")
print(sellers["seller_id"].duplicated().sum())

print("Missing values in Sellers:")
print(sellers.isna().sum())
print("Duplicate rows in Sellers:")
print(sellers.duplicated().sum())
print("Cleaned Sellers Dataset:")
print(sellers.head())

print("Data types:")
print(sellers.dtypes)

print("Dataset shape:")
print(sellers.shape)

sellers.to_parquet(
    processed_path / "sellers.parquet",
    index=False
)
print("Sellers dataset exported successfully.")

# Clean olist_customers_dataset
customers["customer_zip_code_prefix"] = (customers["customer_zip_code_prefix"].astype("string").str.zfill(5).str.strip())
customers["customer_id"] = (
    customers["customer_id"]
    .astype("string")
    .str.strip()
)
customers["customer_unique_id"] = (
    customers["customer_unique_id"]
    .astype("string")
    .str.strip()
)

customers["customer_zip_code_prefix"] = (
    customers["customer_zip_code_prefix"]
    .astype("string")
    .str.strip()
    .str.zfill(5)
)

customers["customer_city"] = (
    customers["customer_city"]
    .str.strip()
    .str.lower()
    .str.replace(r"\s+", " ", regex=True)
)

customers["customer_state"] = (
    customers["customer_state"]
    .str.strip()
    .str.upper()
)

print("Missing customer IDs:")
print(customers["customer_id"].isna().sum())

print("Duplicate customer IDs:")
print(customers["customer_id"].duplicated().sum())

print("Missing unique customer IDs:")
print(customers["customer_unique_id"].isna().sum())

print("Cleaned Customers Dataset:")
print(customers.head())

print("Customers Data Types:")
customers.info()

customers.to_parquet(
    processed_path /"customers.parquet",
    index = False
)
print("Customers dataset exported successfully.")

#Clean olist_orders_dataset
orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"], errors="coerce"
)

orders["order_approved_at"] = pd.to_datetime(
    orders["order_approved_at"], errors="coerce"
)

orders["order_delivered_carrier_date"] = pd.to_datetime(
    orders["order_delivered_carrier_date"], errors="coerce"
)

orders["order_delivered_customer_date"] = pd.to_datetime(
    orders["order_delivered_customer_date"], errors="coerce"
)

orders["order_estimated_delivery_date"] = pd.to_datetime(
    orders["order_estimated_delivery_date"], errors="coerce"
)

orders["order_id"] = (
    orders["order_id"]
    .astype("string")
    .str.strip()
)
orders["customer_id"] = (
    orders["customer_id"]
    .astype("string")
    .str.strip()
)
orders["order_status"] = (
    orders["order_status"]
    .astype("string")
    .str.strip()
    .str.lower()
)
print("Order status distribution:")
print(orders["order_status"].value_counts())

print("Missing order IDs:")
print(orders["order_id"].isna().sum())

print("Duplicate order IDs:")
print(orders["order_id"].duplicated().sum())
print("Cleaned Orders Dataset:")
print(orders.head())

print("Orders Data Types:")
orders.info()

print("Dataset shape:")
print(orders.shape)

print("Missing customer foreign keys:")
print(orders["customer_id"].isna().sum())

print("Empty customer foreign keys:")
print(orders["customer_id"].eq("").sum())

print("Invalid customer foreign keys:")
print(
    (~orders["customer_id"].isin(
        customers["customer_id"]
    )).sum()
)

orders.to_parquet(
    processed_path /"orders.parquet",
    index = False 
)
print("Orders dataset exported successfully.")

#Clean olist_order_reviews_dataset

reviews["review_creation_date"] = pd.to_datetime(
    reviews["review_creation_date"], errors="coerce"
)
reviews["review_answer_timestamp"] = pd.to_datetime(
    reviews["review_answer_timestamp"], errors="coerce"
)
reviews["order_id"] = reviews["order_id"].astype("string").str.strip()
reviews["review_id"] = reviews["review_id"].astype("string").str.strip()

print("Reviews Data Types:")
reviews.info()

print("Missing values in Reviews:")
print(reviews.isna().sum())

print("Duplicate rows in Reviews:")
print(reviews.duplicated().sum())

print("Review score distribution:")
print(reviews["review_score"].value_counts())

print("Duplicate review IDs:")
print(reviews["review_id"].duplicated().sum())
reviews["review_comment_title"] = (
    reviews["review_comment_title"]
    .astype("string")
    .str.strip()
    .replace("", pd.NA)
)
reviews["review_comment_message"] = (
    reviews["review_comment_message"]
    .astype("string")
    .str.strip()
    .str.replace(r"\s+", " ", regex=True)
    .replace("", pd.NA)
)
print("Invalid review scores:")
print(
    (~reviews["review_score"].isin([1, 2, 3, 4, 5])).sum()
)

print("Missing values after cleaning:")
print(reviews.isna().sum())

print("Duplicate rows:")
print(reviews.duplicated().sum())

print("Duplicate review IDs:")
print(reviews["review_id"].duplicated().sum())

print("Duplicate order IDs:")
print(reviews["order_id"].duplicated().sum())

print("Reviews Data Types After Cleaning:")
reviews.info()

print("Dataset shape:")
print(reviews.shape)

print("Duplicate composite keys:")
print(
    reviews.duplicated(
        subset=["review_id", "order_id"]
    ).sum()
)
print("Missing composite key values:")

print(
    reviews[["review_id", "order_id"]].isna().sum())

print("Unmatched order IDs in Reviews:")
print(
    (~reviews["order_id"].isin(orders["order_id"])).sum()
)
reviews.to_parquet(
    processed_path / "reviews.parquet",
    index=False
)

print("Reviews dataset exported successfully.")

#Clean olist_order_items_dataset.csv
print("Reviews Data Types:")
print(order_items.head())
print(order_items.info())
order_items["shipping_limit_date"] = pd.to_datetime(order_items["shipping_limit_date"],  errors="coerce")
order_items["order_id"] = order_items["order_id"].astype("string").str.strip()
order_items["seller_id"] = order_items["seller_id"].astype("string").str.strip()
order_items["product_id"] = order_items["product_id"].astype("string").str.strip()
print("Data types after cleaning:")
order_items.info()
print("Invalid prices:")
print((order_items["price"] <= 0).sum())
print("Negative freight values:")
print((order_items["freight_value"] < 0).sum())
print("Invalid order item IDs:")
print((order_items["order_item_id"] <= 0).sum())
print(order_items.head())

print("Missing values:")
print(order_items.isna().sum())

print("Empty IDs:")
print(
    order_items[
        ["order_id", "product_id", "seller_id"]
    ].eq("").sum()
)
print("Duplicates row:")
print(order_items.duplicated().sum())

print("Duplicate order IDs:")
print(order_items["order_id"].duplicated().sum())
print("Duplicate composite primary keys:")
print(
    order_items.duplicated(
        subset=["order_id", "order_item_id"]
    ).sum()
)
print("Missing composite primary key values:")
print(
    order_items[["order_id", "order_item_id"]]
    .isna()
    .sum()
)
print("Empty order IDs:")
print(order_items["order_id"].eq("").sum())

print("Missing foreign keys:")
print(
    order_items[
        ["order_id", "seller_id", "product_id"]
    ].isna().sum()
)
print("Invalid order IDs:")
print(
    (~order_items["order_id"].isin(orders["order_id"])).sum()
)

print("Invalid seller IDs:")
print(
    (~order_items["seller_id"].isin(sellers["seller_id"])).sum()
)

print("Invalid product IDs:")
print(
    (~order_items["product_id"].isin(products["product_id"])).sum()
)
print("Missing values after cleaning:")
print(order_items.isna().sum())

print("Data types after cleaning:")
order_items.info()
order_items.to_parquet(
    processed_path / "order_items.parquet",
    index=False
)

print("Order items dataset exported successfully.")

# Clean olist_order_payments_dataset

payments["order_id"] = (
    payments["order_id"]
    .astype("string")
    .str.strip()
)

payments["payment_type"] = (
    payments["payment_type"]
    .astype("string")
    .str.strip()
    .str.lower()
)

payments["payment_sequential"] = pd.to_numeric(
    payments["payment_sequential"], errors="coerce"
).astype("Int64")

payments["payment_installments"] = pd.to_numeric(
    payments["payment_installments"], errors="coerce"
).astype("Int64")

payments["payment_value"] = pd.to_numeric(
    payments["payment_value"], errors="coerce"
)
print("Missing values:")
print(payments.isna().sum())

print("Empty order IDs:")
print(payments["order_id"].eq("").sum())

print("Duplicate composite primary keys:")
print(
    payments.duplicated(
        subset=["order_id", "payment_sequential"]
    ).sum()
)

print("Invalid order IDs:")
print(
    (~payments["order_id"].isin(orders["order_id"])).sum()
)

print("Invalid payment sequential:")
print((payments["payment_sequential"] <= 0).sum())

print("Negative payment values:")
print((payments["payment_value"] < 0).sum())

print("Invalid payment installments:")
print((payments["payment_installments"] < 0).sum())

print("Payment types:")
print(payments["payment_type"].value_counts(dropna=False))

print("Data types:")
payments.info()

payments.to_parquet(
    processed_path / "payments.parquet",
    index=False
)
print("Payments dataset exported successfully.")

# Clean olist_products_dataset

products["product_id"] = (
    products["product_id"]
    .astype("string")
    .str.strip()
)

products["product_category_name"] = (
    products["product_category_name"]
    .astype("string")
    .str.strip()
    .str.lower()
    .replace("", pd.NA)
)
products = products.rename(
    columns={
        "product_name_lenght": "product_name_length",
        "product_description_lenght": "product_description_length"
    }
)
numeric_columns = [
    "product_name_length",
    "product_description_length",
    "product_photos_qty",
    "product_weight_g",
    "product_length_cm",
    "product_height_cm",
    "product_width_cm"
]

for column in numeric_columns:
    products[column] = pd.to_numeric(
        products[column], errors="coerce"
    )
print("Missing values:")
print(products.isna().sum())

print("Empty product IDs:")
print(products["product_id"].eq("").sum())

print("Duplicate primary keys:")
print(products["product_id"].duplicated().sum())

print("Negative numerical values:")
print((products[numeric_columns] < 0).sum())

print("Zero product weight:")
print(products["product_weight_g"].eq(0).sum())

print("Zero product dimensions:")
print(
    products[
        [
            "product_length_cm",
            "product_height_cm",
            "product_width_cm"
        ]
    ].eq(0).sum()
)

print("Product categories:")
print(products["product_category_name"].value_counts())

print("Data types:")
products.info()

# Handle missing product categories
products["product_category_name"] = (
    products["product_category_name"]
    .fillna("unknown")
)

# Validate missing values after cleaning
print("Missing values after cleaning:")
print(products.isna().sum())

print("Missing product IDs:")
print(products["product_id"].isna().sum())

print("Empty product IDs:")
print(products["product_id"].eq("").sum())

print("Duplicate primary keys:")
print(products["product_id"].duplicated().sum())

print("Invalid product foreign keys:")
print(
    (~order_items["product_id"].isin(
        products["product_id"]
    )).sum()
)
products.to_parquet(
    processed_path / "products.parquet",
    index=False
)

print("Products dataset exported successfully.")

#Clean category_translation
print(category_translation.head())
print(category_translation.shape)

category_translation.info()

print("Missing values:")
print(category_translation.isna().sum())

print("Duplicate rows:")
print(category_translation.duplicated().sum())



category_translation["product_category_name"] = (
    category_translation["product_category_name"]
    .astype("string")
    .str.strip()
    .str.lower()
    .replace("", pd.NA)
)

category_translation["product_category_name_english"] = (
    category_translation["product_category_name_english"]
    .astype("string")
    .str.strip()
    .str.lower()
    .replace("", pd.NA)
)

# Clean product_category_name_translation

category_translation["product_category_name"] = (
    category_translation["product_category_name"]
    .astype("string")
    .str.strip()
    .str.lower()
)

category_translation["product_category_name_english"] = (
    category_translation["product_category_name_english"]
    .astype("string")
    .str.strip()
    .str.lower()
)
print("Missing primary keys:")
print(
    category_translation["product_category_name"]
    .isna().sum()
)

print("Empty values:")
print(category_translation.eq("").sum())

print("Duplicate primary keys:")
print(
    category_translation["product_category_name"]
    .duplicated().sum()
)
print("Missing primary keys:")
print(
    category_translation["product_category_name"]
    .isna().sum()
)

print("Empty values:")
print(category_translation.eq("").sum())

print("Duplicate primary keys:")
print(
    category_translation["product_category_name"]
    .duplicated().sum()
)
print("Untranslated product categories:")

print(
    products.loc[
        ~products["product_category_name"].isin(
            category_translation["product_category_name"]
        ),
        "product_category_name"
    ].value_counts()
)
# Add missing category translations

missing_translations = pd.DataFrame({
    "product_category_name": [
        "unknown",
        "portateis_cozinha_e_preparadores_de_alimentos",
        "pc_gamer"
    ],
    "product_category_name_english": [
        "unknown",
        "portable_kitchen_and_food_preparation_appliances",
        "gaming_pc"
    ]
})

category_translation = pd.concat(
    [category_translation, missing_translations],
    ignore_index=True
).astype("string")

print("Final dataset shape:")
print(category_translation.shape)

print("Missing values after cleaning:")
print(category_translation.isna().sum())

print("Duplicate primary keys:")
print(
    category_translation["product_category_name"]
    .duplicated().sum()
)

print("Remaining untranslated products:")
print(
    (~products["product_category_name"].isin(
        category_translation["product_category_name"]
    )).sum()
)
# Export cleaned category translation dataset

category_translation.to_parquet(
    processed_path / "category_translation.parquet",
    index=False
)

print("Category translation dataset exported successfully.")

# Explore geolocation dataset

print("GEOLOCATION DATASET")

print(geolocation.head())

print("Dataset shape:")
print(geolocation.shape)

print("Data types:")
geolocation.info()

print("Missing values:")
print(geolocation.isna().sum())

print("Duplicate rows:")
print(geolocation.duplicated().sum())

print("Duplicate ZIP codes:")
print(
    geolocation["geolocation_zip_code_prefix"]
    .duplicated().sum()
)

print("Summary statistics:")
print(geolocation.describe())

# Clean geolocation ZIP code

geolocation["geolocation_zip_code_prefix"] = (
    geolocation["geolocation_zip_code_prefix"]
    .astype("string")
    .str.strip()
    .str.zfill(5)
)

geolocation["geolocation_city"] = (
    geolocation["geolocation_city"]
    .astype("string")
    .str.strip()
    .str.lower()
)

geolocation["geolocation_state"] = (
    geolocation["geolocation_state"]
    .astype("string")
    .str.strip()
    .str.upper()
)

geolocation["geolocation_lat"] = pd.to_numeric(
    geolocation["geolocation_lat"],
    errors="coerce"
)

geolocation["geolocation_lng"] = pd.to_numeric(
    geolocation["geolocation_lng"],
    errors="coerce"
)

invalid_coordinates = geolocation[
    ~(
        geolocation["geolocation_lat"].between(-34, 6)
        &
        geolocation["geolocation_lng"].between(-74, -28)
    )
]

print("Invalid coordinates:")
print(len(invalid_coordinates))

print(invalid_coordinates.head(10))

print("Missing values after normalization:")
print(geolocation.isna().sum())

print("Duplicate rows:")
print(geolocation.duplicated().sum())

print("Unique ZIP codes:")
print(
    geolocation["geolocation_zip_code_prefix"]
    .nunique()
)
geolocation = (
    geolocation
    .drop_duplicates()
    .reset_index(drop=True)
)
# Remove exact duplicate rows

geolocation = (
    geolocation
    .drop_duplicates()
    .reset_index(drop=True)
)

print("Rows after removing duplicates:")
print(len(geolocation))

print("Remaining duplicate rows:")
print(geolocation.duplicated().sum())
# Filter out-of-range coordinates

valid_coordinates = (
    geolocation["geolocation_lat"].between(-34, 6)
    &
    geolocation["geolocation_lng"].between(-74, -28)
)

print("Coordinates to remove:")
print((~valid_coordinates).sum())

geolocation = geolocation.loc[
    valid_coordinates
].copy()

print("Remaining rows:")
print(len(geolocation))
# Create geolocation lookup table

geolocation_lookup = (
    geolocation
    .groupby("geolocation_zip_code_prefix", as_index=False)
    .agg(
        geolocation_lat=("geolocation_lat", "median"),
        geolocation_lng=("geolocation_lng", "median"),
        location_count=("geolocation_lat", "size")
    )
)

print("Geolocation lookup shape:")
print(geolocation_lookup.shape)

print(geolocation_lookup.head())

# Validate geolocation primary key

print("Missing ZIP codes:")
print(
    geolocation_lookup["geolocation_zip_code_prefix"]
    .isna().sum()
)

print("Duplicate ZIP codes:")
print(
    geolocation_lookup["geolocation_zip_code_prefix"]
    .duplicated().sum()
)

print("Invalid ZIP code format:")
print(
    (~geolocation_lookup["geolocation_zip_code_prefix"]
     .str.fullmatch(r"\d{5}", na=False)).sum()
)

print("Missing values:")
print(geolocation_lookup.isna().sum())

# Validate geolocation coverage

print("Customers without matching geolocation:")
print(
    (~customers["customer_zip_code_prefix"].isin(
        geolocation_lookup["geolocation_zip_code_prefix"]
    )).sum()
)

print("Sellers without matching geolocation:")
print(
    (~sellers["seller_zip_code_prefix"].isin(
        geolocation_lookup["geolocation_zip_code_prefix"]
    )).sum()
)
# Export cleaned geolocation lookup

geolocation_lookup.to_parquet(
    processed_path / "geolocation.parquet",
    index=False
)

print("Geolocation dataset exported successfully.")