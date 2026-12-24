import sys
sys.path.insert(0, ".")

from helpers import ols_report, fmt
from part_a import load_and_clean

raw, df, stats = load_and_clean()

predictors = ["items", "distance_km", "evening_peak", "fruits_veg", "riders_per_open_order"]
corr = df[predictors].corr()

corr_riders_evening = corr.loc["riders_per_open_order", "evening_peak"]
corr_items_distance = corr.loc["items", "distance_km"]

print("riders vs evening =", round(corr_riders_evening, 4))
print("items vs distance =", round(corr_items_distance, 4))



full_table, full_r2, full_n = ols_report(df[predictors], df["delivery_min"])

final_predictors = ["items", "distance_km", "evening_peak", "fruits_veg"]
table, r2, n = ols_report(df[final_predictors], df["delivery_min"])
table.to_csv("outputs/part_c_regression.csv", index_label="term", float_format="%.4f")

print("full model r2 =", round(full_r2, 4))
print("full model evening =", round(full_table.loc["evening_peak", "coef"], 4))
print("full model riders =", round(full_table.loc["riders_per_open_order", "coef"], 4))
print("final model orders =", n)
print("final model r2 =", round(r2, 4))
print(table.round(4))



fixes = {
    "evening_peak_capacity": table.loc["evening_peak", "coef"] * stats["evening_peak_orders"],
    "fruits_veg_picking": table.loc["fruits_veg", "coef"] * stats["fruits_veg_orders"],
    "shorter_radius_0_5km": table.loc["distance_km", "coef"] * 0.5 * n,
}
ranked = sorted(fixes.items(), key=lambda pair: pair[1], reverse=True)

for name, minutes in ranked:
    print(name, "=", round(minutes, 4))
    
    
    


def predict(row):
    total = table.loc["intercept", "coef"]
    for name in final_predictors:
        total = total + table.loc[name, "coef"] * row[name]
    return total


df["residual"] = df["delivery_min"] - df.apply(predict, axis=1)
by_cluster = df.groupby("cluster")["residual"].mean().sort_values(ascending=False)
by_cluster.to_csv("outputs/part_c_residual_by_cluster.csv", index_label="cluster", header=["residual"], float_format="%.4f")

flagged = sorted(by_cluster[by_cluster > 0.5].index)

results = {
    "corr_riders_evening_peak": corr_riders_evening,
    "corr_items_distance": corr_items_distance,
    "full_model_r2": full_r2,
    "full_model_coef_evening_peak": full_table.loc["evening_peak", "coef"],
    "full_model_coef_riders": full_table.loc["riders_per_open_order", "coef"],
    "model_n": n,
    "model_r2": r2,
}
for name in ["intercept"] + final_predictors:
    results["coef_" + name] = table.loc[name, "coef"]
    results["p_" + name] = table.loc[name, "p_value"]

for position, (name, minutes) in enumerate(ranked, start=1):
    results[f"fix_rank_{position}"] = name
    results[f"fix_rank_{position}_minutes_saved"] = minutes

results["clusters_flagged_residual_gt_0_5"] = "; ".join(flagged) if flagged else "none"
results["top_residual_cluster"] = by_cluster.index[0]
results["top_residual_cluster_mean"] = by_cluster.iloc[0]

with open("outputs/part_c_results.txt", "w") as f:
    for key, value in results.items():
        f.write(f"{key} = {fmt(value)}\n")

print(by_cluster.round(4))
print("Saved", len(results), "results")