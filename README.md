# Customer Churn Analysis

**Problem statement:** A company is losing customers and does not know who is likely to leave or why.

**What we improve:** Clean the raw data, find churn reasons, show high-risk groups in a dashboard and recommend actions.

**Data:** Synthetic (computer-generated) practice data, not from a real company. Churn patterns were built into it.

## How to run (VS Code terminal, inside this folder)
    pip install -r requirements.txt
    python python/1_clean_data.py
    python python/2_run_sql.py
Then follow powerbi/dashboard_steps.md

## Findings
(Write your own after running.)
- Overall churn: 30.55% (611 of 2000)
- Month-to-month: 45.18%, Two year: 9.40%
- Fiber optic: 36.0%
- 0-11 months: 42.2%

Recommendations: offer yearly plan discounts, check fiber service, support new customers.

![Dashboard](dashboard.png)