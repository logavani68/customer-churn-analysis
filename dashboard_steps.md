# Power BI Dashboard Steps
1. Power BI Desktop > Get data > Text/CSV > output/customer_churn_clean.csv > Load
2. New measure (one at a time):

```
Total Customers = COUNTROWS(customer_churn_clean)
Churned = CALCULATE([Total Customers], customer_churn_clean[churn] = "Yes")
Churn Rate = DIVIDE([Churned], [Total Customers])
```
Format Churn Rate as a percentage.

3. Cards: Total Customers, Churned, Churn Rate
4. Bar charts: Churn Rate by contract, internet_service and tenure_group
5. Slicers: gender, contract
6. Save as powerbi/churn_dashboard.pbix
