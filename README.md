# 📊 Enterprise Retail Sales Intelligence Dashboard

### Turning Retail Transactions into Actionable Business Insights

An end-to-end retail analytics project built using Python, Pandas, Plotly, SQL and Streamlit to transform historical transaction data into meaningful business intelligence.

🌐 **[LAUNCH LIVE DASHBOARD](https://retail-sales-intelligencegit-03.streamlit.app/)** | 💻 **[VIEW SOURCE CODE](https://github.com/ruthvik-vr/retail-sales-intelligence)**

---

## 📌 Project Overview

Retail businesses generate thousands of transactions, but raw transaction records alone cannot explain business performance.

This project transforms the UCI Online Retail dataset into an interactive business intelligence dashboard.

The application helps explore:

- How revenue changes over time.
- Which countries contribute the most revenue.
- Which products generate the highest sales.
- How customers behave across purchase-frequency segments.
- How returns and cancellations affect transaction analysis.

**Project objective:** Convert raw retail data into meaningful insights that support better business understanding and data-driven decisions.

---

## 🧭 Explore This Project

| Section | Description |
|---|---|
| [Business Problem](#-business-problem) | What problem does this project solve? |
| [Technology Stack](#-technology-stack) | Tools and technologies used |
| [Dashboard Features](#-dashboard-features) | What can users explore? |
| [Business Insights](#-key-business-insights) | What did the analysis reveal? |
| [Project Workflow](#-project-workflow) | How was the project developed? |
| [Methodology](#-methodology) | Data preparation and analytical approach |
| [Run Locally](#-run-the-project-locally) | How to run the application |
| [Future Scope](#-future-improvements) | What comes next? |

---

## 🎯 Business Problem

Retail decision-makers need to understand business performance beyond total sales.

Some important questions include:

1. Is revenue increasing or decreasing?
2. Which geographical markets generate the highest revenue?
3. Which products perform best?
4. Are customers making repeat purchases?
5. Which countries and products show declining performance?
6. How significant are returns and cancellations?

This project addresses these questions through data cleaning, exploratory analysis, business intelligence and interactive visualisation.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming and data processing |
| Pandas | Data cleaning and manipulation |
| SQL | Structured business data analysis |
| Plotly | Interactive data visualisation |
| Streamlit | Interactive dashboard development |
| GitHub | Version control and project hosting |
| Streamlit Cloud | Live application deployment |

---

## 📊 Dashboard Features

**1. Executive Overview**

Explore five key performance indicators:

- Total Revenue
- Total Invoices
- Total Customers
- Units Sold
- Average Order Value

**2. Revenue Trend Analysis**

Understand monthly revenue patterns and identify changes in business performance.

**3. Country Performance**

Explore the top 10 countries based on revenue contribution.

**4. Product Performance**

Identify the top 10 merchandise products by revenue, excluding DOTCOM POSTAGE.

**5. Customer Intelligence**

Explore customer segments based on purchase frequency:

- Occasional: 1–2 invoices
- Repeat: 3–9 invoices
- Frequent: 10 or more invoices

**6. Returns and Cancellations**

Understand return/credit values and cancellation records separately from completed sales.

**7. Comparable Revenue Analysis**

Compare the first nine days of November and December 2011 to avoid comparing a partial month with a complete month.

---

## 💡 Key Business Insights

### Revenue Growth Analysis

| Metric | Result |
|---|---:|
| November 1–9 Revenue | £452,457.93 |
| December 1–9 Revenue | £637,790.33 |
| Comparable Revenue Change | +40.96% |

**Business interpretation:**

Revenue increased by 40.96% during the comparable nine-day period.

This indicates stronger revenue performance in the first nine days of December compared with the equivalent November period.

### Declining Business Segments

The analysis identified:

- **Country with largest decline:** Switzerland
- **Product with largest decline:** WHITE HANGING HEART T-LIGHT HOLDER

**Business recommendation:**

Investigate changes in order volume, customer activity, pricing, inventory availability and returns to understand the possible reasons behind these declines.

These findings are signals for further investigation, not proof of their causes.

---

## 🔄 Project Workflow

The project was developed through the following stages:

| Stage | Activity | Status |
|---|---|---|
| 1 | Dataset acquisition | ✅ |
| 2 | Data cleaning and preparation | ✅ |
| 3 | Exploratory data analysis | ✅ |
| 4 | SQL business analysis | ✅ |
| 5 | Revenue and customer analysis | ✅ |
| 6 | Business insights and comparisons | ✅ |
| 7 | Dashboard development | ✅ |
| 8 | Cloud deployment and validation | ✅ |

### Project Architecture

```text
Raw Retail Transaction Data
          |
          ▼
Data Cleaning & Preparation
          |
          ▼
Processed CSV Datasets
          |
          ▼
Python & Pandas Analysis
          |
          ▼
Business Intelligence
          |
          ▼
Plotly Visualisations
          |
          ▼
Streamlit Dashboard
          |
          ▼
GitHub + Cloud Deployment
          |
          ▼
Live Interactive Dashboard
```

---

## 🔍 Methodology

<details>
<summary><b>1. Data Preparation and Cleaning</b></summary>

The transaction dataset was processed into separate datasets for:

- Completed sales
- Returns
- Cancellations

Invoice dates were converted into datetime format. Missing country values were handled as Unknown in the dashboard.

</details>

<details>
<summary><b>2. Revenue and Business Analysis</b></summary>

Analysed revenue, invoices, customers, products and geographical performance.

Revenue was calculated using the completed-sale line values.

Returns and cancellations were analysed separately.

</details>

<details>
<summary><b>3. Customer Segmentation</b></summary>

Customers were grouped according to invoice frequency within the selected date range.

This provides an illustrative view of occasional, repeat and frequent customers.

</details>

<details>
<summary><b>4. Dashboard Development</b></summary>

Developed an interactive Streamlit application using Plotly charts.

Users can explore results through country selection and date-range filters.

</details>

<details>
<summary><b>5. Deployment</b></summary>

Uploaded application files and datasets to GitHub and deployed the dashboard through Streamlit Community Cloud.

The deployed application was tested for data loading, filters, KPIs, visualisations and browser refresh behaviour.

</details>

---

## 📁 Repository Structure

```text
retail-sales-intelligence/
│
├── app.py
├── requirements.txt
├── README.md
├── LICENSE
│
├── cleaning_report.csv
├── country_revenue_changes.csv
├── monthly_sales.csv
├── product_revenue_changes.csv
│
├── retail_cleaned.csv.gz
├── retail_returns.csv.gz
└── retail_cancellations.csv.gz
```

---

## 🚀 Run the Project Locally

**Step 1:** Clone the repository.

```bash
git clone https://github.com/ruthvik-vr/retail-sales-intelligence.git
```

**Step 2:** Enter the project directory.

```bash
cd retail-sales-intelligence
```

**Step 3:** Install dependencies.

```bash
pip install -r requirements.txt
```

**Step 4:** Launch the dashboard.

```bash
streamlit run app.py
```

---

## 📋 Project Validation

The deployed dashboard passed the following checks:

- [x] Dashboard opens without errors.
- [x] Country filters work correctly.
- [x] Date filters work correctly.
- [x] KPI values update with filters.
- [x] Monthly revenue chart works.
- [x] Product and country charts work.
- [x] Returns and cancellations load.
- [x] Comparable revenue shows +40.96%.
- [x] Dashboard works after refreshing the browser.

---

## ⚠️ Data Limitations and Assumptions

- Dataset source: UCI Online Retail.
- Historical period: December 2010 – December 2011.
- The dataset ends on 9 December 2011.
- Revenue is not equivalent to profit.
- Product cost information is unavailable.
- Customer segments are illustrative frequency-based classifications.
- The comparable revenue analysis uses the first nine days of each month.
- Identified declines require further investigation before drawing causal conclusions.

---

## 🔮 Future Improvements

Potential enhancements include:

- Predictive customer churn modelling.
- Customer lifetime value analysis.
- Cohort-based customer retention.
- Automated data refresh pipelines.
- Advanced forecasting.
- Downloadable business reports.
- Additional interactive analytical features.

---

## 👨‍💻 Project Information

**Project:** Enterprise Retail Sales Intelligence Dashboard

**Category:** Data Analytics | Business Intelligence

**Dataset:** UCI Online Retail

**Tools:** Python, SQL, Pandas, Plotly, Streamlit

**Deployment:** Streamlit Community Cloud

🌐 **[Explore the Live Dashboard](https://retail-sales-intelligencegit-03.streamlit.app/)**

💻 **[Explore the GitHub Repository](https://github.com/ruthvik-vr/retail-sales-intelligence)**

---

*Built as an end-to-end data analytics portfolio project to demonstrate data preparation, business analysis, interactive visualisation and deployment.*
