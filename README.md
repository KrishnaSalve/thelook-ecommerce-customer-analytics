# Customer Funnel & Cohort Growth Analysis (CAC / LTV)

**Revenue is growing — but is the business built on keeping customers, or constantly buying new ones?**

An end-to-end eCommerce analytics project analysing customer acquisition, purchase funnel performance, cohort retention, customer lifetime value, and channel-level LTV:CAC.

The project uses **Google BigQuery (SQL)** for data exploration and preparation, **Python** for analysis and visualisation, and **Tableau Public** for interactive business reporting.

---

## TL;DR — Key Findings

Acquisition works, but customer retention is weak. The headline metrics indicate a healthy top of funnel, while the underlying customer behaviour suggests that the business relies heavily on acquiring new customers.

| # | Finding | Evidence |
|---|---|---|
| 1 | **58% of carts are abandoned** | 681K sessions viewed products → 432K added to cart → 182K purchased |
| 2 | **69% of customers buy exactly once** | Orders per customer: 69% one order, 22% two, 6% three, 2% four or more |
| 3 | **Repeat-purchase retention declines after Month 1** | Cohort heatmap: Month 1 retention approximately 3–8%, settling at 1–3% |
| 4 | **Revenue is concentrated** | Search contributes approximately 70% of revenue; LTV is right-skewed (median ~$80, P90 $277, P99 $601) |

**Business Recommendation:** The two highest-leverage opportunities are improving checkout conversion and increasing repeat purchases. Both can potentially improve revenue without proportionately increasing customer acquisition spending.

Channel reallocation is a secondary opportunity, but the channel-level CAC analysis uses modelled assumptions rather than actual advertising expenditure.

---

## Dashboard

**Tableau Public:** [View Interactive Dashboard](https://public.tableau.com/views/CustomerFunnelandCohortGrowthAnalysis/Dashboard1?:language=en-US&publish=yes&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link)

![Tableau Dashboard](docs/images/tableau_dashboard.png)

The interactive dashboard combines four analytical views:

- Conversion Funnel
- Orders per Customer
- Cohort Retention
- Customer Lifetime Value Distribution

### Python Visualisations

| Conversion Funnel | Orders per Customer |
|---|---|
| ![Funnel](charts/funnel.png) | ![Orders per Customer](charts/orders_per_customer.png) |

| Cohort Retention | LTV Distribution |
|---|---|
| ![Cohort Retention](charts/cohort_retention_heatmap.png) | ![LTV Distribution](charts/ltv_distribution.png) |

---

## Tech Stack

| Tool | Purpose |
|---|---|
| Google BigQuery | SQL-based data exploration and analysis |
| SQL | Data profiling, transformations, aggregations, and analytical dataset preparation |
| Python | Data analysis and visualisation |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib | Chart generation |
| Jupyter Notebook | Interactive analysis and documentation |
| Tableau Public | Interactive business dashboard |
| Git & GitHub | Version control and project hosting |

---

## Dataset

**Source:** [The Look eCommerce Dataset – Google BigQuery Public Dataset](https://console.cloud.google.com/marketplace/product/bigquery-public-data/thelook-ecommerce)

BigQuery source:

`bigquery-public-data.thelook_ecommerce`

The Look eCommerce is a synthetic but realistic retail dataset containing information about customers, orders, products, order items, website events, and traffic sources.

The project uses SQL queries in Google BigQuery to explore the source tables and prepare analytical datasets.

---

## Data Analysis Workflow

The project follows a SQL-to-Python-to-Tableau workflow.

1. **Data Exploration – BigQuery:** Executed SQL queries to understand the source tables, data structure, customer behaviour, and ecommerce metrics.
2. **Data Preparation – BigQuery SQL:** Created analytical datasets for cohort retention, customer LTV, channel performance, and funnel analysis.
3. **Data Export – CSV:** Downloaded the BigQuery query results as CSV files and stored them in the project's `data/` directory.
4. **Python Analysis:** Imported the downloaded CSV files into a Jupyter Notebook using Pandas.
5. **Data Visualisation:** Analysed customer behaviour and generated charts using Matplotlib.
6. **Dashboard Development:** Presented the analytical findings through an interactive Tableau dashboard.

**Data flow:**

`BigQuery → SQL Queries → CSV Exports → Python / Jupyter Notebook → Visualisations → Tableau Dashboard`

**Important:** The Jupyter Notebook uses locally stored CSV files as its input. It does not connect directly to BigQuery.

The overall funnel file (`funnel.csv`) was manually prepared using the funnel figures, while the other analytical CSVs were exported from BigQuery.

---

## Analytical Areas

### 1. Conversion Funnel Analysis

- Analysed product-view, add-to-cart, and purchase sessions.
- Measured conversion between funnel stages.
- Identified cart abandonment and major conversion drop-offs.

### 2. Cohort Retention Analysis

- Grouped customers by their first purchase month.
- Analysed repeat-purchase behaviour over subsequent months.
- Calculated monthly retention percentages.
- Visualised retention patterns using a cohort heatmap.

### 3. Customer Lifetime Value Analysis

- Analysed lifetime revenue per customer.
- Calculated median, P90, and P99 LTV.
- Examined the distribution of customer value.
- Identified revenue concentration among higher-value customers.

### 4. Orders per Customer

- Analysed customer purchase frequency.
- Identified one-time purchasers.
- Measured the share of customers making repeat purchases.

### 5. Channel Performance and LTV:CAC

- Compared revenue and customer performance across acquisition channels.
- Evaluated LTV:CAC using modelled customer acquisition costs.
- Identified the limitations of using assumed acquisition costs.

---

## SQL Files

The project includes two SQL files:

| File | Purpose |
|---|---|
| `sql/profile_thelook.sql` | Data profiling and exploration of the source tables |
| `sql/prepare_thelook.sql` | SQL queries used to prepare the analytical datasets |

The SQL queries were executed in Google BigQuery. Their results were downloaded as CSV files for subsequent Python analysis.

---

## Repository Structure

```text
thelook-ecommerce-customer-analytics/
│
├── data/
│   ├── Channel Summary.csv
│   ├── Cohort Retention.csv
│   ├── Funnel By Channel.csv
│   ├── funnel.csv
│   └── LTV per Customer.csv
│
├── sql/
│   ├── profile_thelook.sql
│   └── prepare_thelook.sql
│
├── notebooks/
│   └── Analyze - The Look Ecommerce.ipynb
│
├── scripts/
│   └── analyze_thelook.py
│
├── dashboards/
│   └── Customer Funnel and Cohort Growth Analysis.twb
│
├── charts/
│   ├── cohort_retention_heatmap.png
│   ├── funnel.png
│   ├── ltv_distribution.png
│   └── orders_per_customer.png
│
├── docs/
│   └── images/
│       └── tableau_dashboard.png
│
├── README.md
└── requirements.txt
```

---

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/KrishnaSalve/thelook-ecommerce-customer-analytics.git

cd thelook-ecommerce-customer-analytics
```

### 2. Create a Python virtual environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

For macOS/Linux:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Jupyter Notebook

```bash
jupyter notebook
```

Open:

`notebooks/Analyze - The Look Ecommerce.ipynb`

Execute the cells in order to reproduce the analysis and visualisations.

### 5. Run the Python script

From the project root:

```bash
python scripts/analyze_thelook.py
```

The script generates the cohort retention, LTV distribution, orders-per-customer, and funnel charts in the `charts/` directory.

---

## Important Analytical Caveats

This project uses a learning dataset, and the limitations of the available data must be considered when interpreting the results.

**1. CAC is modelled, not actual.**

The dataset does not contain actual advertising expenditure. Therefore, channel-level CAC is based on documented assumptions:

| Channel | Assumed CAC |
|---|---:|
| Search | $8 |
| Display | $12 |
| Facebook | $10 |
| Email | $2 |
| Organic | $1 |

Consequently, channel-level LTV:CAC is a demonstration of the methodology. Channel rankings depend on the assumed CAC values rather than verified advertising costs.

**2. LTV and conversion are relatively flat across channels.**

The synthetic dataset shows broadly similar LTV and purchaser rates across channels. Therefore, the strongest data-driven findings are related to funnel performance, customer retention, and revenue concentration rather than channel selection.

**3. Funnel analysis is session-based.**

The funnel measures distinct sessions at each stage. It should not be interpreted as a customer-level conversion funnel.

---

## What This Project Demonstrates

- **Business Analysis:** Translating ecommerce performance data into business questions and actionable recommendations.
- **SQL:** Querying and preparing analytical datasets using Google BigQuery.
- **Python:** Performing data analysis and visualisation using Pandas, NumPy, and Matplotlib.
- **Customer Analytics:** Cohort retention, purchase frequency, and lifetime value analysis.
- **Business Intelligence:** Building an interactive Tableau dashboard.
- **Analytical Thinking:** Identifying data limitations and distinguishing modelled assumptions from actual business evidence.

---

## Author

**Krishna Salve** — MIS / Data Analyst

- [LinkedIn](https://www.linkedin.com/in/krishnasalve)  
- [GitHub](https://github.com/KrishnaSalve)