
import os
import sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

import os
import importlib.util
import pandas as pd

from helpers import fmt, ols_report

# Load Part A cleaning function
spec = importlib.util.spec_from_file_location(
    "part_a",
    os.path.join(ROOT, "code", "part_a.py")
)
part_a = importlib.util.module_from_spec(spec)
spec.loader.exec_module(part_a)

# Load cleaned data
df, audit = part_a.clean_orders()

os.makedirs("outputs", exist_ok=True)

# --------------------------------------------------
# 1. CORRELATION ANALYSIS
# --------------------------------------------------

corr_cols = [
    "delivery_min",
    "items",
    "distance_km",
    "evening_peak",
    "fruits_veg",
    "riders_per_open_order"
]

corr_matrix = df[corr_cols].corr()

corr_riders_evening_peak = corr_matrix.loc[
    "riders_per_open_order", "evening_peak"
]

corr_items_distance = corr_matrix.loc[
    "items", "distance_km"
]

# --------------------------------------------------
# 2. FULL REGRESSION MODEL
# --------------------------------------------------

full_predictors = [
    "items",
    "distance_km",
    "evening_peak",
    "fruits_veg",
    "riders_per_open_order"
]

X_full = df[full_predictors]
y = df["delivery_min"]

full_table, full_r2, full_n = ols_report(X_full, y)

full_model_coef_evening_peak = full_table.loc[
    "evening_peak", "coef"
]

full_model_coef_riders = full_table.loc[
    "riders_per_open_order", "coef"
]

# --------------------------------------------------
# 3. FINAL REGRESSION MODEL
# --------------------------------------------------

final_predictors = [
    "items",
    "distance_km",
    "evening_peak",
    "fruits_veg"
]

X = df[final_predictors]

final_table, model_r2, model_n = ols_report(X, y)

# Save regression table
regression_output = final_table.reset_index()
regression_output = regression_output.rename(
    columns={"index": "term"}
)

regression_output.to_csv(
    "outputs/part_c_regression.csv",
    index=False
)

# --------------------------------------------------
# 4. COEFFICIENTS AND P-VALUES
# --------------------------------------------------

model_values = {}

for term in ["intercept"] + final_predictors:
    model_values[f"coef_{term}"] = final_table.loc[term, "coef"]
    model_values[f"p_{term}"] = final_table.loc[term, "p_value"]

# --------------------------------------------------
# 5. OPERATIONAL FIX ESTIMATES
# --------------------------------------------------

evening_coef = final_table.loc["evening_peak", "coef"]
fruits_coef = final_table.loc["fruits_veg", "coef"]
distance_coef = final_table.loc["distance_km", "coef"]

evening_orders = int(df["evening_peak"].sum())
fruits_orders = int(df["fruits_veg"].sum())

fixes = {
    "evening_peak_capacity": evening_coef * evening_orders,
    "fruits_veg_picking": fruits_coef * fruits_orders,
    "shorter_radius_0_5km": distance_coef * 0.5 * model_n
}

ranked_fixes = sorted(
    fixes.items(),
    key=lambda x: x[1],
    reverse=True
)

# --------------------------------------------------
# 6. RESIDUAL ANALYSIS
# --------------------------------------------------

def predict_delivery(row):
    return (
        final_table.loc["intercept", "coef"]
        + final_table.loc["items", "coef"] * row["items"]
        + final_table.loc["distance_km", "coef"] * row["distance_km"]
        + final_table.loc["evening_peak", "coef"] * row["evening_peak"]
        + final_table.loc["fruits_veg", "coef"] * row["fruits_veg"]
    )

df["predicted_delivery_min"] = df.apply(
    predict_delivery,
    axis=1
)

df["residual"] = (
    df["delivery_min"] - df["predicted_delivery_min"]
)

residual_by_cluster = (
    df.groupby("cluster")["residual"]
    .mean()
    .reset_index()
    .sort_values("residual", ascending=False)
)

residual_by_cluster.to_csv(
    "outputs/part_c_residual_by_cluster.csv",
    index=False
)

flagged = residual_by_cluster[
    residual_by_cluster["residual"] > 0.5
]

clusters_flagged = ", ".join(flagged["cluster"].tolist())

top_residual_cluster = residual_by_cluster.iloc[0]["cluster"]

top_residual_cluster_mean = residual_by_cluster.iloc[0]["residual"]

# --------------------------------------------------
# 7. RESULTS FILE
# --------------------------------------------------

results = {
    "corr_riders_evening_peak": corr_riders_evening_peak,
    "corr_items_distance": corr_items_distance,
    "full_model_r2": full_r2,
    "full_model_coef_evening_peak": full_model_coef_evening_peak,
    "full_model_coef_riders": full_model_coef_riders,
    "model_n": model_n,
    "model_r2": model_r2,
}

results.update(model_values)

for rank, (fix, minutes) in enumerate(ranked_fixes, start=1):
    results[f"fix_rank_{rank}"] = fix
    results[f"fix_rank_{rank}_minutes_saved"] = minutes

results["clusters_flagged_residual_gt_0_5"] = (
    clusters_flagged if clusters_flagged else "none"
)

results["top_residual_cluster"] = top_residual_cluster
results["top_residual_cluster_mean"] = top_residual_cluster_mean

with open("outputs/part_c_results.txt", "w") as f:
    f.write("PART C RESULTS\n")
    f.write("--------------\n")

    for key, value in results.items():
        f.write(f"{key} = {fmt(value)}\n")

print("PART C COMPLETED")
print("----------------")

for key, value in results.items():
    print(f"{key} = {fmt(value)}")

print("\nRegression CSV saved.")
print("Residual CSV saved.")
print("Results saved to outputs/part_c_results.txt")
