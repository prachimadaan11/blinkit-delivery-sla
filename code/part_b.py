import sys
sys.path.insert(0, ".")

import pandas as pd

from helpers import welch_test, fmt
from part_a import load_and_clean

raw, df, stats = load_and_clean()

df["cell"] = df["cluster"] + " | " + df["band"]

grouped = df.groupby("cell")
cell_table = pd.DataFrame({
    "orders": grouped["order_id"].count(),
    "on_time_pct": grouped["on_time"].mean() * 100,
    "mean_delivery_min": grouped["delivery_min"].mean(),
})
cell_table = cell_table[cell_table["orders"] >= 150]
cell_table = cell_table.sort_values(by="on_time_pct", ascending=True)

cell_table.to_csv("outputs/part_b_cell_table.csv", index_label="cell", float_format="%.4f")

print("cells kept =", len(cell_table))
print(cell_table.head(4))



def make_table(column):
    grouped = df.groupby(column)
    table = pd.DataFrame({
        "orders": grouped["order_id"].count(),
        "on_time_pct": grouped["on_time"].mean() * 100,
        "mean_delivery_min": grouped["delivery_min"].mean(),
    })
    return table.sort_values(by="on_time_pct", ascending=True)


for column in ["band", "category", "cluster"]:
    table = make_table(column)
    table.to_csv(f"outputs/part_b_{column}_table.csv", index_label=column, float_format="%.4f")
    print(table.round(1).to_string())
    
    


results = {}
results["cells_with_150_or_more"] = len(cell_table)

for i in range(3):
    results[f"bottleneck_{i + 1}"] = cell_table.index[i]
    results[f"bottleneck_{i + 1}_on_time_pct"] = cell_table["on_time_pct"].iloc[i]

results["fourth_lowest_cell"] = cell_table.index[3]
results["fourth_lowest_on_time_pct"] = cell_table["on_time_pct"].iloc[3]

for column in ["band", "category", "cluster"]:
    table = make_table(column)
    results[f"lowest_{column}"] = table.index[0]
    results[f"lowest_{column}_on_time_pct"] = table["on_time_pct"].iloc[0]

worst_three = cell_table.index[:3]
in_bottleneck = df["cell"].isin(worst_three)
results["bottleneck_orders"] = int(in_bottleneck.sum())


def add_test(name, a, b):
    mean_a, mean_b, t, dof, p = welch_test(a, b)
    results[f"{name}_mean_a"] = mean_a
    results[f"{name}_mean_b"] = mean_b
    results[f"{name}_t"] = t
    results[f"{name}_df"] = dof
    results[f"{name}_p_one_tail"] = p
    results[f"{name}_reject_h0"] = bool(p < 0.05)


add_test("test1", df.loc[~in_bottleneck, "delivery_min"], df.loc[in_bottleneck, "delivery_min"])
add_test("test2", df.loc[df["cluster"] == "Thane", "delivery_min"], df.loc[df["cluster"] == "Powai", "delivery_min"])

with open("outputs/part_b_results.txt", "w") as f:
    for key, value in results.items():
        f.write(f"{key} = {fmt(value)}\n")

print("Saved", len(results), "results to outputs/part_b_results.txt")