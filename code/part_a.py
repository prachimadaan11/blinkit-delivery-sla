import sys
sys.path.insert(0, ".")

import pandas as pd

from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

CLUSTER_NAMES = {
    "andheri": "Andheri",
    "andheri w": "Andheri",
    "powai": "Powai",
    "thane": "Thane",
    "koramangala": "Koramangala",
    "kormangala": "Koramangala",
    "whitefield": "Whitefield",
    "white field": "Whitefield",
    "hsr": "HSR Layout",
    "hsr layout": "HSR Layout",
}


def clean_cluster(text):
    return CLUSTER_NAMES[text.strip().lower()]


def clean_category(text):
    return text.strip().lower().replace(" and ", " & ").title()


def get_hour(ts):
    return int(ts[11:13])


def get_band(hour):
    if hour <= 10:
        return "Morning"
    if hour <= 14:
        return "Lunch"
    if hour <= 18:
        return "Afternoon"
    return "Evening"


def load_and_clean():
    """It returns the raw table, the clean table and the counts made while cleaning."""
    raw = load_csv("data/orders_raw.csv")
    stats = {}  # a notebook where each count is written down

    # dropping the duplicates
    df = drop_exact_duplicates(raw).copy()
    stats["raw_rows"] = len(raw)
    stats["duplicate_rows"] = len(raw) - len(df)
    stats["rows_after_dedupe"] = len(df)

    # counting the defects
    stats["blank_delivery_min"] = int(df["delivery_min"].isna().sum())
    stats["impossible_delivery"] = int((df["delivery_min"] > 90).sum())
    stats["impossible_distance"] = int((df["distance_km"] > 10).sum())
    stats["distinct_cluster_spellings_before"] = count_distinct(df["cluster"])
    stats["distinct_category_spellings_before"] = count_distinct(df["category"])

    # standardising the text
    df["cluster"] = df["cluster"].map(clean_cluster)
    df["category"] = df["category"].map(clean_category)
    stats["distinct_cluster_after"] = count_distinct(df["cluster"])
    stats["distinct_category_after"] = count_distinct(df["category"])

    # impossible values (distance over 10 kms and delivery time taking over 90 mins) 
    # (medians calculated before replacing)
    median_delivery = float(df.loc[df["delivery_min"] <= 90, "delivery_min"].median())
    median_distance = float(df.loc[df["distance_km"] <= 10, "distance_km"].median())
    df.loc[df["delivery_min"] > 90, "delivery_min"] = median_delivery
    df.loc[df["distance_km"] > 10, "distance_km"] = median_distance
    stats["median_valid_delivery"] = median_delivery
    stats["median_valid_distance"] = median_distance

    # dropping blank delivery times
    df = df.dropna().copy()

    # new columns
    df["order_date"] = pd.to_datetime(df["order_ts"]).dt.normalize()
    df["order_hour"] = df["order_ts"].map(get_hour)
    df["band"] = df["order_hour"].map(get_band)
    df["on_time"] = (df["delivery_min"] <= 10).astype(int)
    df["on_time_strict"] = (df["delivery_min"] < 10).astype(int)
    df["fruits_veg"] = (df["category"] == "Fruits & Vegetables").astype(int)
    df["evening_peak"] = (df["band"] == "Evening").astype(int)

    stats["rows_clean"] = len(df)
    stats["distinct_order_dates"] = count_distinct(df["order_date"])
    stats["orders_mumbai"] = int((df["city"] == "Mumbai").sum())
    stats["orders_bengaluru"] = int((df["city"] == "Bengaluru").sum())
    stats["on_time_pct"] = df["on_time"].mean() * 100
    stats["on_time_pct_strict"] = df["on_time_strict"].mean() * 100
    stats["mean_delivery_min"] = df["delivery_min"].mean()
    stats["median_delivery_min"] = df["delivery_min"].median()
    stats["fruits_veg_orders"] = int(df["fruits_veg"].sum())
    stats["evening_peak_orders"] = int(df["evening_peak"].sum())

    return raw, df, stats


if __name__ == "__main__":
    raw, df, stats = load_and_clean()

    with open("outputs/fingerprint.txt", "w") as f:
        f.write(f"orders_raw.csv rows = {len(raw)}\n")
        f.write(f"sum of items = {int(raw['items'].sum())}\n")
        f.write(f"sum of store_id = {int(raw['store_id'].sum())}\n")

    with open("outputs/part_a_results.txt", "w") as f:
        for key, value in stats.items():
            f.write(f"{key} = {fmt(value)}\n")

        print(f"Cleaning done: {len(df)} usable orders out of {len(raw)} rows. Results are in outputs.")




