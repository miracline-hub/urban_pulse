
USE urban_pulse_db;

-- 1. Total distinct requests
SELECT COUNT(DISTINCT unique_key) AS total_requests
FROM service_requests;

-- 2. Top 10 complaint categories
SELECT complaint_type, COUNT(*) AS request_count
FROM service_requests
GROUP BY complaint_type
ORDER BY request_count DESC
LIMIT 10;

-- 3. Agency workload
SELECT agency, COUNT(*) AS request_count
FROM service_requests
GROUP BY agency
ORDER BY request_count DESC;

-- 4. Borough-wise request volume
SELECT borough, COUNT(*) AS request_count
FROM service_requests
GROUP BY borough
ORDER BY request_count DESC;

-- 5. Monthly complaint trend
SELECT
    DATE_FORMAT(created_date, '%Y-%m') AS request_month,
    COUNT(*) AS request_count
FROM service_requests
WHERE created_date IS NOT NULL
GROUP BY request_month
ORDER BY request_month;

-- 6. Weekday and hourly demand
SELECT created_weekday, created_hour,
       COUNT(*) AS request_count
FROM service_requests
GROUP BY created_weekday, created_hour
ORDER BY request_count DESC;

-- 7. Request status distribution
SELECT status, COUNT(*) AS request_count
FROM service_requests
GROUP BY status
ORDER BY request_count DESC;

-- 8. Resolution duration statistics
SELECT
    COUNT(resolution_hours) AS valid_records,
    AVG(resolution_hours) AS mean_hours,
    MIN(resolution_hours) AS minimum_hours,
    MAX(resolution_hours) AS maximum_hours,
    STDDEV_POP(resolution_hours) AS std_deviation
FROM service_requests
WHERE resolution_hours >= 0;

-- 9. Median resolution by complaint category
WITH ranked AS (
    SELECT complaint_type, resolution_hours,
        ROW_NUMBER() OVER (
            PARTITION BY complaint_type
            ORDER BY resolution_hours
        ) AS rn,
        COUNT(*) OVER (
            PARTITION BY complaint_type
        ) AS cnt
    FROM service_requests
    WHERE resolution_hours >= 0
)
SELECT complaint_type,
       AVG(resolution_hours) AS median_resolution_hours
FROM ranked
WHERE rn IN (
    FLOOR((cnt + 1) / 2),
    FLOOR((cnt + 2) / 2)
)
GROUP BY complaint_type
ORDER BY median_resolution_hours DESC;

-- 10. Median resolution by agency
WITH ranked AS (
    SELECT agency, resolution_hours,
        ROW_NUMBER() OVER (
            PARTITION BY agency
            ORDER BY resolution_hours
        ) AS rn,
        COUNT(*) OVER (
            PARTITION BY agency
        ) AS cnt
    FROM service_requests
    WHERE resolution_hours >= 0
)
SELECT agency,
       AVG(resolution_hours) AS median_resolution_hours
FROM ranked
WHERE rn IN (
    FLOOR((cnt + 1) / 2),
    FLOOR((cnt + 2) / 2)
)
GROUP BY agency
ORDER BY median_resolution_hours DESC;

-- 11. IQR outlier analysis
WITH ranked AS (
    SELECT
        resolution_hours,
        ROW_NUMBER() OVER (ORDER BY resolution_hours) AS rn,
        COUNT(*) OVER () AS cnt
    FROM service_requests
    WHERE resolution_hours >= 0
),
quartiles AS (
    SELECT
        AVG(CASE WHEN rn IN (
            FLOOR((cnt + 3) / 4),
            FLOOR((cnt + 4) / 4)
        ) THEN resolution_hours END) AS q1,
        AVG(CASE WHEN rn IN (
            FLOOR((3 * cnt + 3) / 4),
            FLOOR((3 * cnt + 4) / 4)
        ) THEN resolution_hours END) AS q3
    FROM ranked
),
limits AS (
    SELECT q1, q3, q3 + 1.5 * (q3 - q1) AS upper_bound
    FROM quartiles
)
SELECT
    q1, q3,
    (q3 - q1) AS iqr,
    upper_bound,
    (SELECT COUNT(*)
     FROM service_requests
     WHERE resolution_hours >= 0
         AND resolution_hours > limits.upper_bound)
     AS outlier_count
FROM limits;

-- 12. Resolution distribution and skewness
WITH valid AS (
    SELECT resolution_hours
    FROM service_requests
    WHERE resolution_hours >= 0
),
stats AS (
    SELECT
        AVG(resolution_hours) AS mean_hours,
        STDDEV_POP(resolution_hours) AS std_dev
    FROM valid
)
SELECT
    COUNT(*) AS valid_records,
    s.mean_hours,
    s.std_dev,
    MIN(v.resolution_hours) AS min_hours,
    MAX(v.resolution_hours) AS max_hours,
    CASE
        WHEN s.std_dev = 0 THEN NULL
        ELSE AVG(POWER(v.resolution_hours - s.mean_hours, 3))
             / POWER(s.std_dev, 3)
    END AS skewness
FROM valid v
CROSS JOIN stats s
GROUP BY s.mean_hours, s.std_dev;
-- 13. Geographic concentration
SELECT
    borough,
    COUNT(*) AS total_requests,
    SUM(CASE
        WHEN latitude IS NOT NULL
         AND longitude IS NOT NULL
        THEN 1 ELSE 0
    END) AS requests_with_coordinates
FROM service_requests
GROUP BY borough
ORDER BY total_requests DESC;

-- 14. Closure rate by borough
SELECT
    borough,
    COUNT(*) AS total_requests,
    SUM(CASE WHEN status = 'CLOSED' THEN 1 ELSE 0 END)
        AS closed_requests,
    ROUND(
        100.0 * SUM(CASE WHEN status = 'CLOSED' THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS closure_rate_percent
FROM service_requests
GROUP BY borough
ORDER BY closure_rate_percent DESC;

-- 15. High-volume categories with long median resolution
WITH ranked AS (
    SELECT complaint_type, resolution_hours,
        ROW_NUMBER() OVER (
            PARTITION BY complaint_type
            ORDER BY resolution_hours
        ) AS rn,
        COUNT(*) OVER (
            PARTITION BY complaint_type
        ) AS cnt
    FROM service_requests
    WHERE resolution_hours >= 0
),
medians AS (
    SELECT complaint_type,
           AVG(resolution_hours) AS median_resolution_hours
    FROM ranked
    WHERE rn IN (
        FLOOR((cnt + 1) / 2),
        FLOOR((cnt + 2) / 2)
    )
    GROUP BY complaint_type
),
volumes AS (
    SELECT complaint_type, COUNT(*) AS request_count
    FROM service_requests
    GROUP BY complaint_type
)
SELECT
    v.complaint_type,
    v.request_count,
    m.median_resolution_hours
FROM volumes v
JOIN medians m
    ON v.complaint_type = m.complaint_type
WHERE v.request_count >= 500
ORDER BY m.median_resolution_hours DESC;
