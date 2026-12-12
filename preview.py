"""Preview order exceptions from the public Impact Lab sample. No network calls."""
import csv
import sys
from collections import defaultdict
from pathlib import Path


def review(path):
    orders = defaultdict(list)
    with path.open(encoding="utf-8-sig", newline="") as src:
        for row in csv.DictReader(src):
            flag = row["line_result"]
            if flag not in {"reduced", "removed", "short at pick"}:
                continue
            before = row["cases_ordered"]
            after = row["cases_picked"] or row["cases_released"]
            stage = "picked" if row["cases_picked"] else "released"
            if before.isdigit() and after.isdigit() and int(after) < int(before) and (
                flag != "removed" or int(after) == 0
            ):
                note = f"{before} cases ordered, {after} {stage}"
            else:
                note = f"CHECK with warehouse ({flag}, ordered={before}, {stage}={after})"
            orders[row["order_no"]].append(f"{row['description']} - {note}")
    return orders


if __name__ == "__main__":
    orders = review(Path(sys.argv[1]))
    print(f"{sum(map(len, orders.values()))} flagged lines across {len(orders)} orders")
    for order in sys.argv[2:] or sorted(orders):
        print(order, *orders.get(order, ["No matching flags"]), sep="\n  ")
