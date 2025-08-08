# Sprint 5 - Project: Statistical Rate Analysis - Megaline

## Project Objective

The objective of this project is to analyze the behavior of telecommunications company **Megaline** customers and determine which of its two prepaid plans—**Surf** or **Ultimate**—generates the most revenue. To do so, statistical analysis techniques and hypothesis testing will be used.

---

## Project Description

In a role as a data analyst for Megaline, I have been provided with a dataset containing information on 500 customers, including:

- Personal and subscription data
- Call, message, and internet usage logs
- Rate plan details

The task is to conduct an exploratory and statistical analysis to answer the following questions:

1. Which rate generates the most average revenue?
2. Are there significant differences in revenue across geographic regions?

---

## Project Structure

1. **Data Loading and Exploration**
- Reading CSV Files
- Reviewing Data Types and Missing Values

2. **Data Preparation**
- Type Conversion
- Data Cleaning
- Calculating Monthly Metrics per User:
- Minutes Used
- SMS Sent
- Data Consumed
- Monthly Revenue

3. **Exploratory Analysis**
- Descriptive Statistics (Mean, Variance, Standard Deviation)
- Visualizing Distributions (Histograms)

4. **Hypothesis Testing**
- Revenue Comparison Between Plans
- Revenue Comparison Between Regions

5. **Conclusions**
- Summary of Findings
- Recommendations for the Sales Team

---

## Datasets

- `megaline_calls.csv`
- `megaline_internet.csv`
- `megaline_messages.csv`
- `megaline_plans.csv`
- `megaline_users.csv`

---

## Hypothesis Testing

The following hypotheses were tested:

1. **H₀:** The average income of Surf and Ultimate users is equal.
**H₁:** The average income of Surf and Ultimate users is different.

2. **H₀:** The average income of users in NY-NJ is equal to that of other regions.
**H₁:** The average income of users in NY-NJ is different from that of other regions.

---

## Checklist

- Quality of data cleaning and preparation
- Clarity of visualization and analysis
- Statistical reasoning in hypothesis testing
- Code organization and explanations
- Well-founded conclusions

---

## Tools

- Python
- Pandas
- Matplotlib / Seaborn
- Math
- SciPy