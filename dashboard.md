# Duka Electronics H1 2026 — Looker Studio Dashboard

* **Public Link:** [View Duka Electronics H1 2026 Dashboard](https://datastudio.google.com/reporting/0e09b101-0a83-4958-bea5-008a50284931)
* **Dataset:** `duka_sales.csv` (H1 2026 sales orders, seed `2026`, `n = 1,000` orders across January–June 2026)
* **Source Notebook:** [Duka Board Report Notebook (`board_report.ipynb`)](https://colab.research.google.com/drive/1JyOI1V5-_nRpF0ZSXT1tRE5QStBq7w5r?usp=sharing)

## Included Components
* **Scorecards:** Headline KPIs including Total Revenue (`KES 89,393,000`), Total Orders (`1,000`), Units Sold, and Average Order Value (`KES`).
* **Monthly Trend:** Revenue progression across H1 2026 (`Jan`–`Jun`) using `Order Date` parsed via `PARSE_DATE("%Y-%m-%d", order_date)`.
* **Breakdowns:** Revenue and volume splits across `branch`, `channel`, `product`, and `price_band`.
* **Filter Controls:** Interactive controls for `Order Date`, `branch`, `channel`, and `price_band` to slice metrics live.

## Screenshots

### Overview View
![Looker Studio Overview](figures/looker_overview.png)
*Full H1 2026 dashboard view showing scorecards, trend line, breakdowns, and filter controls.*

### Filtered View
![Looker Studio Filtered View](figures/looker_filtered.png)
*Filtered view showing scorecards and charts dynamically updating when a filter selection is applied.*
