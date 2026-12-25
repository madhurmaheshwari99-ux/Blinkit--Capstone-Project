
import os
import sys
import importlib.util

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from helpers import fmt, welch_test

# Load Part A cleaning function directly
spec = importlib.util.spec_from_file_location(
    "part_a",
    os.path.join(ROOT, "code", "part_a.py")
)
part_a = importlib.util.module_from_spec(spec)
spec.loader.exec_module(part_a)


def run_part_b():

    os.makedirs(os.path.join(ROOT, "outputs"), exist_ok=True)

    # Reuse the cleaned dataset from Part A
    df, audit = part_a.clean_orders()

    # 1. Cluster + time-band analysis
    cell_table = (
        df.groupby(["cluster", "band"])
        .agg(
            orders=("order_id", "count"),
            on_time_pct=("on_time", "mean"),
            mean_delivery_min=("delivery_min", "mean")
        )
        .reset_index()
    )

    cell_table["on_time_pct"] *= 100

    cell_table = (
        cell_table[cell_table["orders"] >= 150]
        .sort_values("on_time_pct")
        .reset_index(drop=True)
    )

    # 2. Time-band analysis
    band_table = (
        df.groupby("band")
        .agg(
            orders=("order_id", "count"),
            on_time_pct=("on_time", "mean"),
            mean_delivery_min=("delivery_min", "mean")
        )
        .reset_index()
    )

    band_table["on_time_pct"] *= 100
    band_table = band_table.sort_values("on_time_pct").reset_index(drop=True)

    # 3. Category analysis
    category_table = (
        df.groupby("category")
        .agg(
            orders=("order_id", "count"),
            on_time_pct=("on_time", "mean"),
            mean_delivery_min=("delivery_min", "mean")
        )
        .reset_index()
    )

    category_table["on_time_pct"] *= 100
    category_table = category_table.sort_values("on_time_pct").reset_index(drop=True)

    # 4. Cluster analysis
    cluster_table = (
        df.groupby("cluster")
        .agg(
            orders=("order_id", "count"),
            on_time_pct=("on_time", "mean"),
            mean_delivery_min=("delivery_min", "mean")
        )
        .reset_index()
    )

    cluster_table["on_time_pct"] *= 100
    cluster_table = cluster_table.sort_values("on_time_pct").reset_index(drop=True)

    # 5. Identify three worst-performing combinations
    bottlenecks = cell_table.head(3).copy()
    fourth = cell_table.iloc[3]

    bottleneck_index = pd.MultiIndex.from_frame(
        bottlenecks[["cluster", "band"]]
    )

    order_index = pd.MultiIndex.from_frame(
        df[["cluster", "band"]]
    )

    bottleneck_mask = order_index.isin(bottleneck_index)

    bottleneck_data = df[bottleneck_mask]
    other_data = df[~bottleneck_mask]

    bottleneck_orders = len(bottleneck_data)

    # 6. Statistical Test 1: bottleneck vs other orders
    test1_mean_a, test1_mean_b, test1_t, test1_df, test1_p = welch_test(
        other_data["delivery_min"],
        bottleneck_data["delivery_min"]
    )

    test1_reject = test1_p < 0.05

    # 7. Statistical Test 2: Thane vs Powai
    thane = df[df["cluster"] == "Thane"]["delivery_min"]
    powai = df[df["cluster"] == "Powai"]["delivery_min"]

    test2_mean_a, test2_mean_b, test2_t, test2_df, test2_p = welch_test(
        thane, powai
    )

    test2_reject = test2_p < 0.05

    # 8. Save all four analysis tables
    cell_table.to_csv(
        os.path.join(ROOT, "outputs", "part_b_cell_table.csv"),
        index=False
    )

    band_table.to_csv(
        os.path.join(ROOT, "outputs", "part_b_band_table.csv"),
        index=False
    )

    category_table.to_csv(
        os.path.join(ROOT, "outputs", "part_b_category_table.csv"),
        index=False
    )

    cluster_table.to_csv(
        os.path.join(ROOT, "outputs", "part_b_cluster_table.csv"),
        index=False
    )

    # 9. Prepare required results
    results = {
        "cells_with_150_or_more": len(cell_table),

        "bottleneck_1": (
            f"{bottlenecks.iloc[0]['cluster']} | "
            f"{bottlenecks.iloc[0]['band']}"
        ),
        "bottleneck_1_on_time_pct": bottlenecks.iloc[0]["on_time_pct"],

        "bottleneck_2": (
            f"{bottlenecks.iloc[1]['cluster']} | "
            f"{bottlenecks.iloc[1]['band']}"
        ),
        "bottleneck_2_on_time_pct": bottlenecks.iloc[1]["on_time_pct"],

        "bottleneck_3": (
            f"{bottlenecks.iloc[2]['cluster']} | "
            f"{bottlenecks.iloc[2]['band']}"
        ),
        "bottleneck_3_on_time_pct": bottlenecks.iloc[2]["on_time_pct"],

        "fourth_lowest_cell": (
            f"{fourth['cluster']} | {fourth['band']}"
        ),
        "fourth_lowest_on_time_pct": fourth["on_time_pct"],

        "lowest_band": band_table.iloc[0]["band"],
        "lowest_band_on_time_pct": band_table.iloc[0]["on_time_pct"],

        "lowest_category": category_table.iloc[0]["category"],
        "lowest_category_on_time_pct": category_table.iloc[0]["on_time_pct"],

        "lowest_cluster": cluster_table.iloc[0]["cluster"],
        "lowest_cluster_on_time_pct": cluster_table.iloc[0]["on_time_pct"],

        "bottleneck_orders": bottleneck_orders,

        "test1_mean_a": test1_mean_a,
        "test1_mean_b": test1_mean_b,
        "test1_t": test1_t,
        "test1_df": test1_df,
        "test1_p_one_tail": test1_p,
        "test1_reject_h0": test1_reject,

        "test2_mean_a": test2_mean_a,
        "test2_mean_b": test2_mean_b,
        "test2_t": test2_t,
        "test2_df": test2_df,
        "test2_p_one_tail": test2_p,
        "test2_reject_h0": test2_reject
    }

    # 10. Write results file in the required order
    output_path = os.path.join(
        ROOT, "outputs", "part_b_results.txt"
    )

    with open(output_path, "w") as file:
        for key, value in results.items():
            file.write(f"{key} = {fmt(value)}\n")

    print("PART B COMPLETED")
    print("----------------")

    for key, value in results.items():
        print(f"{key} = {fmt(value)}")

    print("\nFour CSV analysis tables saved.")
    print("Results saved to outputs/part_b_results.txt")


if __name__ == "__main__":
    run_part_b()
