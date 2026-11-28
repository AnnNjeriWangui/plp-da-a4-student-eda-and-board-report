# Student Performance EDA & Duka Electronics H1 2026 Board Report

Exploratory data analysis of secondary school performance (`student_performance.csv`, seed `55`) paired with board-level reporting and an interactive Looker Studio dashboard for Duka Electronics H1 2026 sales (`duka_sales.csv`, seed `2026`).

## Board Summary (Duka Electronics — H1 2026)
In H1 2026 (January–June), Duka Electronics generated **KES 89,393,000** in total revenue across **1,000 orders**, reflecting strong top-line demand for consumer electronics. Sales performance is concentrated across specific branches, sales channels, and product tiers rather than evenly spread across the catalog, making targeted allocation critical ahead of the second half of the year. While monthly activity remained active throughout H1 2026, relying on flat inventory and uniform promotion across all segments risks stockouts on high-moving items and under-utilized capacity in slower segments. For H2 2026, leadership should prioritize stock replenishment for top-performing products in leading branches, strengthen digital and remote order conversion alongside in-store sales, and time promotional campaigns around peak monthly demand windows while tracking margin and order value closely.

## Final Board Report
![Duka Electronics H1 2026 Board Report](reports/duka_board_report.png)

## Links & Deliverables

| Deliverable | Location / Link | Description |
| :--- | :--- | :--- |
| **Looker Studio Dashboard** | [View Interactive Dashboard](https://datastudio.google.com/reporting/0e09b101-0a83-4958-bea5-008a50284931) | Interactive H1 2026 dashboard with scorecards, trend, breakdowns, and filters |
| **Dashboard Documentation** | [`dashboard.md`](dashboard.md) | Public dashboard link and overview/filtered screenshots |
| **Board Report Notebook** | [Open in Google Colab](https://colab.research.google.com/drive/1JyOI1V5-_nRpF0ZSXT1tRE5QStBq7w5r?usp=sharing) (`board_report.ipynb`) | Storyboard, KPI summary, chart makeover, and board report generation |
| **Student EDA Notebook** | [Open in Google Colab](https://colab.research.google.com/drive/1lO_u4vWInF9F0JHv425h1Wim3Fe8ABn8?usp=sharing) (`student_eda.ipynb`) | Structure, univariate, bivariate, multivariate, and hypothesis testing |
| **Executive Report Image** | [`reports/duka_board_report.png`](reports/duka_board_report.png) | Single-page board summary visual |

## Repository Structure
* `generate_data.py` — Generates `student_performance.csv` (seed `55`, 1,200 rows) and `duka_sales.csv` (seed `2026`, 1,000 rows)
* `student_eda.ipynb` — Student performance exploratory data analysis notebook
* `board_report.ipynb` — Duka Electronics board report and chart makeover notebook
* `dashboard.md` — Looker Studio dashboard link and screenshots
* `figures/` — Exported EDA charts, `before.png`, `after.png`, and Looker Studio screenshots
* `reports/duka_board_report.png` — Final visual board report
* `requirements.txt` — Python dependencies

## How to Reproduce
```bash
pip install -r requirements.txt
python generate_data.py
