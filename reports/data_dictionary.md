# URBAN_PULSE – Data Dictionary

## Dataset Description
The service_requests table contains NYC 311 service request records used for complaint analysis.

## Column Definitions

| Column | Data Type | Description |
|---|---|---|
| unique_key | BIGINT | Unique identifier for each service request. |
| created_date | DATETIME | Date and time when the complaint was created. |
| closed_date | DATETIME | Date and time when the complaint was closed. |
| agency | VARCHAR(20) | Agency responsible for handling the request. |
| complaint_type | VARCHAR(255) | Category or type of complaint. |
| borough | VARCHAR(50) | NYC borough associated with the complaint. |
| status | VARCHAR(50) | Current recorded status of the request. |
| latitude | DECIMAL(10,7) | Geographic latitude of the complaint location. |
| longitude | DECIMAL(10,7) | Geographic longitude of the complaint location. |
| resolution_hours | DECIMAL(12,2) | Time taken to resolve the request, in hours. |
| is_closed | TINYINT(1) | Indicates whether the request is closed (1) or not (0). |
| created_year | INT | Year in which the request was created. |
| created_month | INT | Month in which the request was created. |
| created_weekday | VARCHAR(20) | Weekday on which the request was created. |
| created_hour | INT | Hour of the day when the request was created. |

## Notes
- Each record represents a service request.
- unique_key is the primary key.
- resolution_hours is a derived duration field.
- created_year, created_month, created_weekday and created_hour are derived from created_date.
- Latitude and longitude support geographical analysis.
- Missing values may occur in date, location and other fields.
