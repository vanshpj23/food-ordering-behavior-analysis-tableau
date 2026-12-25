"""Flask web portal for Food Ordering Behaviour and Consumer Trends."""

from __future__ import annotations

import functools
import os
from pathlib import Path
from typing import Any

from flask import Flask, jsonify, render_template

from analysis.eda_summary import compute_summary

app = Flask(__name__)

DATASET_PATH = Path(__file__).resolve().parent / "data" / "food_ordering_behavior_dataset.csv"


@functools.lru_cache(maxsize=1)
def get_dataset_summary() -> dict[str, Any] | None:
    """Compute and cache summary metrics from the local CSV dataset."""
    if not DATASET_PATH.is_file():
        return None
    return compute_summary(DATASET_PATH)


@app.route("/")
def home():
    summary = get_dataset_summary()
    return render_template("index.html", kpis=summary["kpis"] if summary else None)


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.route("/story")
def story():
    return render_template("story.html")


@app.route("/insights")
def insights():
    summary = get_dataset_summary()
    return render_template("insights.html", summary=summary)


@app.route("/api/summary")
def api_summary():
    summary = get_dataset_summary()
    if summary is None:
        return jsonify({"error": "Dataset file not found at data/food_ordering_behavior_dataset.csv"}), 404
    return jsonify(summary)


if __name__ == "__main__":
    debug_mode = os.environ.get("FLASK_DEBUG", "false").lower() == "true"
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="127.0.0.1", port=port, debug=debug_mode)
