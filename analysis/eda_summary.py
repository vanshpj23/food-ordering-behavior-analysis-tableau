"""Exploratory data analysis utilities for Food Ordering Behaviour dataset.

Uses only the Python standard library so it runs without extra installs.
Can be run directly as a CLI or imported by the Flask web portal.
"""

from __future__ import annotations

import argparse
import collections
import csv
import json
import statistics
import sys
from pathlib import Path
from typing import Any

DEFAULT_CSV_PATH = (
    Path(__file__).resolve().parent.parent / "data" / "food_ordering_behavior_dataset.csv"
)

BREAKDOWN_COLUMNS = [
    ("cuisine", "Cuisine"),
    ("city", "City"),
    ("meal_type", "Meal Type"),
    ("restaurant_type", "Restaurant Type"),
    ("order_time", "Order Time"),
    ("day_type", "Day Type"),
    ("company", "Company"),
    ("mood", "Mood"),
    ("hunger_level", "Hunger Level"),
    ("discount_applied", "Discount Applied"),
    ("is_repeat_order", "Repeat Order"),
    ("rainy_weather", "Rainy Weather"),
]


def format_inr(value: float, decimals: int = 0) -> str:
    """Format a number using Indian digit grouping (e.g. 2,73,86,555)."""
    sign = "-" if value < 0 else ""
    value = abs(value)
    if decimals > 0:
        formatted = f"{value:.{decimals}f}"
        int_part, dec_part = formatted.split(".")
        dec_suffix = f".{dec_part}"
    else:
        int_part = str(round(value))
        dec_suffix = ""

    if len(int_part) <= 3:
        grouped = int_part
    else:
        last3 = int_part[-3:]
        rest = int_part[:-3]
        chunks = []
        while len(rest) > 2:
            chunks.insert(0, rest[-2:])
            rest = rest[:-2]
        if rest:
            chunks.insert(0, rest)
        grouped = ",".join(chunks) + "," + last3

    return f"{sign}\u20b9{grouped}{dec_suffix}"


def compute_summary(csv_path: Path | str = DEFAULT_CSV_PATH) -> dict[str, Any]:
    """Load the dataset CSV and compute verified KPIs and category breakdowns."""
    path = Path(csv_path)
    if not path.is_file():
        raise FileNotFoundError(f"Dataset not found at {path}")

    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        columns = list(reader.fieldnames or [])
        rows = list(reader)

    if not rows:
        raise ValueError(f"Dataset at {path} contains no rows")

    total_orders = len(rows)
    unique_users = len({r["user_id"] for r in rows})
    missing_counts = {
        col: sum(1 for r in rows if r.get(col) is None or str(r.get(col)).strip() == "")
        for col in columns
    }
    total_missing = sum(missing_counts.values())

    order_values = [float(r["order_value"]) for r in rows]
    delivery_fees = [float(r["delivery_fee"]) for r in rows]
    ratings = [float(r["rating_given"]) for r in rows]
    times = [float(r["time_taken_to_order"]) for r in rows]
    ages = [int(float(r["age"])) for r in rows]

    total_revenue = sum(order_values)
    total_delivery_fees = sum(delivery_fees)
    avg_order_value = statistics.mean(order_values)
    avg_delivery_fee = statistics.mean(delivery_fees)
    avg_rating = statistics.mean(ratings)
    avg_time_to_order = statistics.mean(times)
    avg_age = statistics.mean(ages)

    repeat_orders = sum(1 for r in rows if r["is_repeat_order"].strip().lower() == "yes")
    discounted_orders = sum(1 for r in rows if r["discount_applied"].strip().lower() == "yes")

    kpis = {
        "total_orders": total_orders,
        "unique_users": unique_users,
        "total_revenue": round(total_revenue, 2),
        "total_revenue_formatted": format_inr(total_revenue),
        "total_delivery_fees": round(total_delivery_fees, 2),
        "total_delivery_fees_formatted": format_inr(total_delivery_fees),
        "avg_order_value": round(avg_order_value, 2),
        "avg_order_value_formatted": format_inr(avg_order_value, decimals=2),
        "avg_delivery_fee": round(avg_delivery_fee, 2),
        "avg_delivery_fee_formatted": format_inr(avg_delivery_fee, decimals=2),
        "avg_rating": round(avg_rating, 3),
        "avg_time_to_order": round(avg_time_to_order, 2),
        "avg_age": round(avg_age, 2),
        "age_min": min(ages),
        "age_max": max(ages),
        "order_value_min": round(min(order_values), 2),
        "order_value_max": round(max(order_values), 2),
        "repeat_order_pct": round(repeat_orders / total_orders * 100, 2),
        "discount_applied_pct": round(discounted_orders / total_orders * 100, 2),
        "total_columns": len(columns),
        "total_missing_values": total_missing,
    }

    breakdowns: dict[str, dict[str, Any]] = {}
    for col, label in BREAKDOWN_COLUMNS:
        counts: collections.Counter[str] = collections.Counter()
        revenues: dict[str, float] = collections.defaultdict(float)
        rating_sums: dict[str, float] = collections.defaultdict(float)
        for r in rows:
            key = r[col].strip()
            counts[key] += 1
            revenues[key] += float(r["order_value"])
            rating_sums[key] += float(r["rating_given"])

        items = []
        for name, count in counts.most_common():
            rev = revenues[name]
            items.append(
                {
                    "name": name,
                    "orders": count,
                    "order_pct": round(count / total_orders * 100, 2),
                    "revenue": round(rev, 2),
                    "revenue_formatted": format_inr(rev),
                    "revenue_pct": round(rev / total_revenue * 100, 2),
                    "avg_order_value": round(rev / count, 2),
                    "avg_rating": round(rating_sums[name] / count, 2),
                }
            )
        breakdowns[col] = {"label": label, "items": items}

    # Top city-cuisine combinations
    pair_counts: collections.Counter[tuple[str, str]] = collections.Counter()
    pair_rev: dict[tuple[str, str], float] = collections.defaultdict(float)
    for r in rows:
        pair = (r["city"].strip(), r["cuisine"].strip())
        pair_counts[pair] += 1
        pair_rev[pair] += float(r["order_value"])

    top_city_cuisines = [
        {
            "city": city,
            "cuisine": cuisine,
            "orders": count,
            "revenue": round(pair_rev[(city, cuisine)], 2),
            "revenue_formatted": format_inr(pair_rev[(city, cuisine)]),
        }
        for (city, cuisine), count in pair_counts.most_common(10)
    ]

    return {
        "dataset": path.name,
        "columns": columns,
        "missing_counts": missing_counts,
        "kpis": kpis,
        "breakdowns": breakdowns,
        "top_city_cuisines": top_city_cuisines,
    }


def print_report(summary: dict[str, Any]) -> None:
    """Print a concise human-readable EDA summary."""
    k = summary["kpis"]
    print(f"Dataset: {summary['dataset']} ({k['total_orders']:,} rows x {k['total_columns']} columns)")
    print(f"Missing values: {k['total_missing_values']}")
    print("-" * 64)
    print(f"Total Orders        : {k['total_orders']:,}")
    print(f"Unique Customers    : {k['unique_users']:,}")
    print(f"Total Revenue       : {k['total_revenue_formatted']}")
    print(f"Total Delivery Fees : {k['total_delivery_fees_formatted']}")
    print(f"Avg Order Value     : {k['avg_order_value_formatted']} (range: {k['order_value_min']:.0f} - {k['order_value_max']:.0f})")
    print(f"Avg Delivery Fee    : {k['avg_delivery_fee_formatted']}")
    print(f"Avg Rating          : {k['avg_rating']:.3f} / 5")
    print(f"Avg Time to Order   : {k['avg_time_to_order']:.2f} min")
    print(f"Customer Age        : {k['age_min']} - {k['age_max']} (avg: {k['avg_age']:.2f})")
    print(f"Repeat Order Share  : {k['repeat_order_pct']:.2f}%")
    print(f"Discounted Orders   : {k['discount_applied_pct']:.2f}%")

    for section in summary["breakdowns"].values():
        print(f"\n{section['label']}:")
        for item in section["items"]:
            print(
                f"  {item['name']:<14} {item['orders']:>6,} ({item['order_pct']:>5.2f}%)  "
                f"Rev: {item['revenue_formatted']:>12} ({item['revenue_pct']:>5.2f}%)  "
                f"Avg Rating: {item['avg_rating']:.2f}"
            )


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass

    parser = argparse.ArgumentParser(
        description="Compute summary KPIs and breakdowns for the Food Ordering Behaviour dataset."
    )
    parser.add_argument("--csv", type=Path, default=DEFAULT_CSV_PATH, help="Path to CSV dataset")
    parser.add_argument("--json", action="store_true", help="Print JSON output instead of text report")
    parser.add_argument("--save", type=Path, default=None, help="Optional path to save JSON summary")
    args = parser.parse_args()

    summary = compute_summary(args.csv)

    if args.save:
        args.save.parent.mkdir(parents=True, exist_ok=True)
        args.save.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"Saved summary JSON to {args.save}")

    if args.json:
        print(json.dumps(summary, indent=2, ensure_ascii=False))
    elif not args.save:
        print_report(summary)


if __name__ == "__main__":
    main()
