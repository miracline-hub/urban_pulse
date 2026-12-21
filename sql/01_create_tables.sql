
CREATE DATABASE IF NOT EXISTS urban_pulse_db;

USE urban_pulse_db;

CREATE TABLE IF NOT EXISTS service_requests (
    unique_key BIGINT NOT NULL,
    created_date DATETIME DEFAULT NULL,
    closed_date DATETIME DEFAULT NULL,
    agency VARCHAR(20) DEFAULT NULL,
    complaint_type VARCHAR(255) DEFAULT NULL,
    borough VARCHAR(50) DEFAULT NULL,
    status VARCHAR(50) DEFAULT NULL,
    latitude DECIMAL(10,7) DEFAULT NULL,
    longitude DECIMAL(10,7) DEFAULT NULL,
    resolution_hours DECIMAL(12,2) DEFAULT NULL,
    is_closed TINYINT(1) DEFAULT NULL,
    created_year INT DEFAULT NULL,
    created_month INT DEFAULT NULL,
    created_weekday VARCHAR(20) DEFAULT NULL,
    created_hour INT DEFAULT NULL,
    PRIMARY KEY (unique_key)
) ENGINE=InnoDB
DEFAULT CHARSET=utf8mb4
COLLATE=utf8mb4_bin;
