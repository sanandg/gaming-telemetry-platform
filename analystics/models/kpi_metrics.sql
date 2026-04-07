-- models/marts/fct_gaming_kpis.sql
WITH daily_stats AS (
    SELECT 
        toStartOfDay(event_timestamp) as report_date,
        user_id,
        SUM(amount_usd) as revenue,
        count(event_type) as activity_count
    FROM {{ ref('stg_events') }}
    GROUP BY report_date, user_id
)

SELECT 
    report_date,
    -- Lifetime Value (LTV) logic
    SUM(revenue) / COUNT(DISTINCT user_id) as ARPU, 
    -- Churn Logic: Users with 0 activity in last 7 days
    COUNT(DISTINCT CASE WHEN activity_count = 0 THEN user_id END) as churned_users,
    -- Fraud Signal
    SUM(CASE WHEN revenue > 500 THEN 1 ELSE 0 END) as high_risk_flags
FROM daily_stats
GROUP BY report_date