
import os
import sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

import pandas as pd
from helpers import load_csv, drop_exact_duplicates, fmt


def clean_orders():

    # 1. Load original data
    df = load_csv("data/orders_raw.csv")

    # 2. Count raw rows
    raw_rows = len(df)

    # 3. Remove exact duplicates
    df = drop_exact_duplicates(df)

    rows_after_dedupe = len(df)
    duplicate_rows = raw_rows - rows_after_dedupe

    # 4. Identify data-quality problems
    blank_delivery_min = int(df["delivery_min"].isna().sum())

    impossible_delivery = int(
        (df["delivery_min"] > 90).sum()
    )

    impossible_distance = int(
        (df["distance_km"] > 10).sum()
    )

    # 5. Count original spellings
    distinct_cluster_spellings_before = int(
        df["cluster"].nunique()
    )

    distinct_category_spellings_before = int(
        df["category"].nunique()
    )

    # 6. Calculate valid medians BEFORE replacing impossible values
    median_valid_delivery = df.loc[
        df["delivery_min"] <= 90, "delivery_min"
    ].median()

    median_valid_distance = df.loc[
        df["distance_km"] <= 10, "distance_km"
    ].median()

    # 7. Standardise cluster names
    cluster_map = {
        "andheri": "Andheri",
        "andheri w": "Andheri",
        "powai": "Powai",
        "thane": "Thane",
        "koramangala": "Koramangala",
        "kormangala": "Koramangala",
        "whitefield": "Whitefield",
        "white field": "Whitefield",
        "hsr": "HSR Layout",
        "hsr layout": "HSR Layout"
    }

    df["cluster"] = (
        df["cluster"].str.strip().str.lower()
        .map(cluster_map)
    )

    # 8. Standardise category names
    df["category"] = (
        df["category"]
        .str.strip()
        .str.lower()
        .str.replace(" and ", " & ", regex=False)
        .str.title()
    )

    distinct_cluster_after = int(df["cluster"].nunique())
    distinct_category_after = int(df["category"].nunique())

    # 9. Replace impossible values with valid medians
    df.loc[
        df["delivery_min"] > 90, "delivery_min"
    ] = median_valid_delivery

    df.loc[
        df["distance_km"] > 10, "distance_km"
    ] = median_valid_distance

    # 10. Remove rows with missing delivery time
    df = df.dropna(subset=["delivery_min"]).copy()

    # 11. Create derived columns
    timestamps = pd.to_datetime(df["order_ts"])

    df["order_date"] = timestamps.dt.normalize()
    df["order_hour"] = timestamps.dt.hour.astype(int)

    def get_band(hour):
        if 6 <= hour <= 10:
            return "Morning"
        elif 11 <= hour <= 14:
            return "Lunch"
        elif 15 <= hour <= 18:
            return "Afternoon"
        elif 19 <= hour <= 22:
            return "Evening"

    df["band"] = df["order_hour"].apply(get_band)

    # Exactly 10 minutes counts as on time
    df["on_time"] = (
        df["delivery_min"] <= 10
    ).astype(int)

    df["on_time_strict"] = (
        df["delivery_min"] < 10
    ).astype(int)

    df["fruits_veg"] = (
        df["category"] == "Fruits & Vegetables"
    ).astype(int)

    df["evening_peak"] = (
        df["band"] == "Evening"
    ).astype(int)

    # 12. Prepare audit information
    audit = {
        "raw_rows": raw_rows,
        "duplicate_rows": duplicate_rows,
        "rows_after_dedupe": rows_after_dedupe,
        "blank_delivery_min": blank_delivery_min,
        "impossible_delivery": impossible_delivery,
        "impossible_distance": impossible_distance,
        "distinct_cluster_spellings_before": distinct_cluster_spellings_before,
        "distinct_category_spellings_before": distinct_category_spellings_before,
        "distinct_cluster_after": distinct_cluster_after,
        "distinct_category_after": distinct_category_after,
        "median_valid_delivery": median_valid_delivery,
        "median_valid_distance": median_valid_distance,
    }

    return df, audit


def run_part_a():

    # Run cleaning
    df, audit = clean_orders()

    # 13. Calculate final KPIs
    results = {
        **audit,
        "rows_clean": len(df),
        "distinct_order_dates": df["order_date"].nunique(),
        "orders_mumbai": (
            df["city"].str.strip().str.lower() == "mumbai"
        ).sum(),
        "orders_bengaluru": (
            df["city"].str.strip().str.lower() == "bengaluru"
        ).sum(),
        "on_time_pct": df["on_time"].mean() * 100,
        "on_time_pct_strict": df["on_time_strict"].mean() * 100,
        "mean_delivery_min": df["delivery_min"].mean(),
        "median_delivery_min": df["delivery_min"].median(),
        "fruits_veg_orders": df["fruits_veg"].sum(),
        "evening_peak_orders": df["evening_peak"].sum(),
    }

    # 14. Save results
    output_path = "outputs/part_a_results.txt"

    with open(output_path, "w") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")

    print("PART A COMPLETED")
    print("----------------")
    for key, value in results.items():
        print(f"{key} = {fmt(value)}")

    return df


if __name__ == "__main__":

    # Preserve the original data fingerprint
    lines = [
        f"orders_raw.csv rows = {len(load_csv('data/orders_raw.csv'))}",
        f"sum of items = {load_csv('data/orders_raw.csv')['items'].sum()}",
        f"sum of store_id = {load_csv('data/orders_raw.csv')['store_id'].sum()}",
    ]

    with open("outputs/fingerprint.txt", "w") as f:
        f.write("\n".join(lines) + "\n")

    print("DATA FINGERPRINT")
    print("\n".join(lines))

    run_part_a()

