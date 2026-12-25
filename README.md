# Food Ordering Behaviour and Consumer Trends

A **Data Analytics with Tableau** capstone project (Skill Wallet) exploring **50,000 food delivery orders** across 6 major Indian cities. The project combines an interactive **Tableau Public** dashboard and 7-point story, a **Python Flask** web portal, a standalone **EDA summary script**, the raw dataset, and final project documentation.

---

## Demo Video

- **Project Walkthrough (`video/Skill wallet.mp4`)**: [View / Download on GitHub](https://github.com/vanshpj23/food-ordering-behavior-analysis-tableau/blob/main/video/Skill%20wallet.mp4)

---

## Live Tableau Public Views

- **Interactive Dashboard (`Dashboard 1`)**: [View on Tableau Public](https://public.tableau.com/app/profile/vansh.jaisinghani/viz/FoodOrderingBehaviourandConsumerTrend/Dashboard1)
- **Guided Data Story (`Story 1`)**: [View on Tableau Public](https://public.tableau.com/app/profile/vansh.jaisinghani/viz/FoodOrderingBehaviourandConsumerTrend/Story1)

---

## Key Metrics (Verified from Dataset)

| Metric | Value |
| :--- | ---: |
| Total Orders | 50,000 |
| Unique Customers | 4,000 |
| Total Revenue (`order_value`) | ₹2,73,86,555 |
| Total Delivery Fees (`delivery_fee`) | ₹29,82,136 |
| Average Order Value (AOV) | ₹547.73 (range: ₹100 – ₹999) |
| Average Delivery Fee | ₹59.64 (range: ₹20 – ₹99) |
| Average Customer Rating | 2.994 / 5 (range: 1 – 5) |
| Average Time Taken to Order | 7.50 min (range: 1 – 14 min) |
| Customer Age Range | 18 – 44 years (avg: 30.98) |
| Repeat Order Rate | 49.97% |
| Discount Applied Share | 50.23% |
| Missing Values | 0 |

---

## Repository Structure

```text
food-ordering-behavior-analysis-tableau/
├── app.py                                              # Flask web portal (/, /dashboard, /story, /insights, /api/summary)
├── analysis/
│   ├── __init__.py
│   └── eda_summary.py                                  # Standalone Python EDA script (stdlib only)
├── data/
│   └── food_ordering_behavior_dataset.csv              # 50,000-row dataset (19 columns, 0 missing values)
├── templates/
│   ├── index.html                                      # Landing page with KPI strip & navigation
│   ├── dashboard.html                                  # Embedded Tableau Public Dashboard (responsive)
│   ├── story.html                                      # Embedded Tableau Public 7-point Story (responsive)
│   └── insights.html                                   # Live quantitative summary tables from CSV
├── video/
│   └── Skill wallet.mp4                                  # Project walkthrough / demo video (74.8 MB)
├── tableau/
│   └── Food Ordering Behaviour and Consumer Trend.twbx # Packaged Tableau workbook (13 sheets, Dashboard 1, Story 1)
├── presentation/
│   └── Food Ordering Analytics Presentation.pptx       # Project presentation slides
├── docs/
│   └── Project_Report_Food_Ordering.docx               # Full project report
├── requirements.txt                                    # Python dependencies (Flask)
├── .gitignore
└── README.md
```

---

## Dataset Overview

**File:** `data/food_ordering_behavior_dataset.csv` (50,000 rows × 19 columns, zero missing values)

| Column | Description |
| :--- | :--- |
| `order_id`, `user_id` | Unique order identifier and customer ID (4,000 unique users) |
| `age` | Customer age (18 – 44) |
| `city` | Mumbai, Pune, Bangalore, Delhi, Chandigarh, Hyderabad |
| `order_time`, `day_type` | Morning / Afternoon / Evening / Night; Weekday / Weekend |
| `cuisine` | Desserts, Fast Food, Chinese, South Indian, Biryani, North Indian |
| `meal_type` | Breakfast, Snacks, Lunch, Dinner |
| `restaurant_type` | Premium, Mid-range, Budget |
| `order_value`, `delivery_fee` | Order amount (INR) and delivery fee (INR) |
| `discount_applied`, `is_repeat_order`, `rainy_weather` | Binary flags (`Yes` / `No`) |
| `time_taken_to_order` | Time taken to place order (minutes, 1 – 14) |
| `rating_given` | Customer rating (1 – 5) |
| `mood`, `hunger_level`, `company` | Stressed / Celebrating / Happy / Lazy; Low / Medium / High; Alone / Partner / Friends / Family |

> **Analytical Note:** Because this dataset is synthetically generated for academic evaluation, order volumes and revenues are nearly uniformly distributed across categories (~16.5%–16.9% per city/cuisine, ~24.8%–25.2% per meal type/time slot, and ~50/50 on binary attributes). Small leaders in the raw sample are **Desserts** (8,452 orders), **Mumbai** (8,443 orders, ₹46,40,319 revenue), **Breakfast** (12,578 orders), and **Premium** restaurants (16,859 orders).

---

## Tableau Workbook Contents

**File:** `tableau/Food Ordering Behaviour and Consumer Trend.twbx`

- **Calculated Fields / Bins:** `Age (bin)`, `Time Taken To Order (bin)`
- **Worksheets (13):**
  - KPIs: `KPI - Total orders`, `KPI - Total revenue`, `KPI - order average value`, `KPI - average rating`
  - Visuals: `Analysis of Orders Across Company Type and Meal Type`, `CIty vs Cuisine`, `Cities by Order Volume`, `Customer Rating Analysis by Meal Type`, `Distribution of Customer Preferences Across Cuisines`, `Distribution of Delivery Time`, `Flavours Across Cities`, `Order Distribution by Age Group and Restaurant Segment`, `Revenue Contribution by Meal Type`
- **Dashboard (`Dashboard 1`):** 1400×900 interactive layout with 4 KPI cards, 8 analytical views, and click-to-filter actions.
- **Story (`Story 1` — 7 points):**
  1. City vs Cuisine
  2. Orders by Age Group
  3. Cuisine Preference Distribution
  4. Company Type × Meal Type Orders
  5. Meal Type vs Customer Rating
  6. Top 5 Cities by Order Volume
  7. Delivery Time Distribution

---

## Getting Started Locally

### 1. Run the EDA summary script (no extra packages needed)
```bash
python analysis/eda_summary.py
```
Optional flags:
```bash
python analysis/eda_summary.py --json
python analysis/eda_summary.py --save analysis/summary_metrics.json
```

### 2. Run the Flask web portal
```bash
python -m venv .venv
# Windows (PowerShell): .venv\Scripts\Activate.ps1
# macOS / Linux:        source .venv/bin/activate

pip install -r requirements.txt
python app.py
```
Then open **http://127.0.0.1:5000** in your browser:
- `/` — Landing page with live KPI cards
- `/dashboard` — Embedded interactive Tableau Public Dashboard
- `/story` — Embedded 7-point Tableau Public Story
- `/insights` — Summary breakdown tables computed from the CSV
- `/api/summary` — JSON summary API

---

## Deliverables Included

- Demo Walkthrough Video (`video/Skill wallet.mp4`)
- Packaged Tableau Workbook (`tableau/Food Ordering Behaviour and Consumer Trend.twbx`)
- PowerPoint Presentation (`presentation/Food Ordering Analytics Presentation.pptx`)
- Project Report (`docs/Project_Report_Food_Ordering.docx`)
- Raw Dataset (`data/food_ordering_behavior_dataset.csv`)
- Python EDA Script (`analysis/eda_summary.py`)
- Flask Web Application (`app.py`, `templates/`, `requirements.txt`)
