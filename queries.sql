-- Overall churn rate
SELECT COUNT(*) AS customers,
       SUM(churn = 'Yes') AS churned,
       ROUND(100.0 * SUM(churn = 'Yes') / COUNT(*), 1) AS churn_rate
FROM customers;

-- Churn by contract type
SELECT contract, COUNT(*) AS customers,
       ROUND(100.0 * SUM(churn = 'Yes') / COUNT(*), 1) AS churn_rate
FROM customers GROUP BY contract ORDER BY churn_rate DESC;

-- Churn by internet service
SELECT internet_service, COUNT(*) AS customers,
       ROUND(100.0 * SUM(churn = 'Yes') / COUNT(*), 1) AS churn_rate
FROM customers GROUP BY internet_service ORDER BY churn_rate DESC;

-- Churn by how long they have stayed
SELECT tenure_group, COUNT(*) AS customers,
       ROUND(100.0 * SUM(churn = 'Yes') / COUNT(*), 1) AS churn_rate
FROM customers GROUP BY tenure_group ORDER BY churn_rate DESC;
