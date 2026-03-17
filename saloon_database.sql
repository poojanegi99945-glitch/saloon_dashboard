-- ============================================================
-- Saloon AI Project - MySQL Database Schema
-- Database: saloon_database
-- Host: localhost | User: root | Port: 3306
-- ============================================================

CREATE DATABASE IF NOT EXISTS saloon_database
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE saloon_database;

-- ============================================================
-- CORE TABLES
-- ============================================================

-- 1. Service Categories (12 types)
CREATE TABLE IF NOT EXISTS service_categories (
    category_id   INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    category_name VARCHAR(100) NOT NULL UNIQUE,
    created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 2. Areas (42 geographic locations)
CREATE TABLE IF NOT EXISTS areas (
    area_id    INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    area_name  VARCHAR(150) NOT NULL UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 3. Customers
CREATE TABLE IF NOT EXISTS customers (
    customer_id   INT UNSIGNED PRIMARY KEY,   -- e.g. 239060 from CSV
    customer_name VARCHAR(200) NOT NULL,
    area_id       INT UNSIGNED,
    email         VARCHAR(255),
    phone         VARCHAR(30),
    created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT fk_customer_area FOREIGN KEY (area_id) REFERENCES areas (area_id)
);

-- 4. Services (catalog)
CREATE TABLE IF NOT EXISTS services (
    service_id    INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    service_name  VARCHAR(200) NOT NULL,
    category_id   INT UNSIGNED NOT NULL,
    base_price_kwd DECIMAL(10,3) DEFAULT 0.000,
    created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_service_category FOREIGN KEY (category_id) REFERENCES service_categories (category_id)
);

-- 5. Staff
CREATE TABLE IF NOT EXISTS staff (
    staff_id    INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    staff_name  VARCHAR(200) NOT NULL UNIQUE,
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 6. Appointments (main transaction table)
CREATE TABLE IF NOT EXISTS appointments (
    id                  INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    appointment_code    VARCHAR(20) NOT NULL UNIQUE,   -- e.g. APP-62400
    customer_id         INT UNSIGNED NOT NULL,
    service_id          INT UNSIGNED NOT NULL,
    staff_id            INT UNSIGNED,
    area_id             INT UNSIGNED,
    appointment_date    DATE NOT NULL,
    appointment_time    TIME,
    price_kwd           DECIMAL(10,3) NOT NULL DEFAULT 0.000,
    no_of_staff         TINYINT UNSIGNED DEFAULT 1,
    payment_type        VARCHAR(50),                   -- KNET, Cash, etc.
    status              VARCHAR(50),                   -- Service Completed, etc.
    paid_amount_kwd     DECIMAL(10,3) DEFAULT 0.000,
    created_at          TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_appt_customer FOREIGN KEY (customer_id) REFERENCES customers (customer_id),
    CONSTRAINT fk_appt_service  FOREIGN KEY (service_id)  REFERENCES services (service_id),
    CONSTRAINT fk_appt_staff    FOREIGN KEY (staff_id)    REFERENCES staff (staff_id),
    CONSTRAINT fk_appt_area     FOREIGN KEY (area_id)     REFERENCES areas (area_id),
    INDEX idx_appt_date       (appointment_date),
    INDEX idx_appt_customer   (customer_id),
    INDEX idx_appt_status     (status)
);

-- ============================================================
-- ANALYSIS OUTPUT TABLES (AI-generated results)
-- ============================================================

-- 7. Customer Segments
CREATE TABLE IF NOT EXISTS customer_segments (
    id                INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    customer_id       INT UNSIGNED NOT NULL,
    segment           ENUM('High-Value','Beauty Maintenance','Luxury','Occasional') NOT NULL,
    total_bookings    INT UNSIGNED DEFAULT 0,
    total_spent_kwd   DECIMAL(10,3) DEFAULT 0.000,
    avg_booking_value DECIMAL(10,3) DEFAULT 0.000,
    analyzed_at       TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_seg_customer FOREIGN KEY (customer_id) REFERENCES customers (customer_id),
    INDEX idx_seg_segment (segment)
);

-- 8. Inactive Customers (45+ days dormant)
CREATE TABLE IF NOT EXISTS inactive_customers (
    id                       INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    customer_id              INT UNSIGNED NOT NULL,
    last_booking_date        DATE NOT NULL,
    days_inactive            INT UNSIGNED NOT NULL,
    service_recommendation   VARCHAR(300),
    analyzed_at              TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_inactive_customer FOREIGN KEY (customer_id) REFERENCES customers (customer_id),
    INDEX idx_inactive_days (days_inactive)
);

-- 9. Upsell Recommendations
CREATE TABLE IF NOT EXISTS upsell_recommendations (
    id                   INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    customer_id          INT UNSIGNED NOT NULL,
    current_service      VARCHAR(200) NOT NULL,
    recommended_service  VARCHAR(200) NOT NULL,
    times_booked         INT UNSIGNED DEFAULT 1,
    priority             ENUM('High','Medium','Low') DEFAULT 'Medium',
    analyzed_at          TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_upsell_customer FOREIGN KEY (customer_id) REFERENCES customers (customer_id),
    INDEX idx_upsell_priority (priority)
);

-- 10. Time-Based Recommendations
CREATE TABLE IF NOT EXISTS time_based_recommendations (
    id                   INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    time_slot            ENUM('Morning','Afternoon','Evening') NOT NULL,
    day_type             ENUM('Weekday','Weekend') NOT NULL,
    recommended_service  VARCHAR(200) NOT NULL,
    appointment_count    INT UNSIGNED DEFAULT 0,
    analyzed_at          TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_time_slot (time_slot),
    INDEX idx_day_type  (day_type)
);

-- 11. Area-Based Recommendations
CREATE TABLE IF NOT EXISTS area_recommendations (
    id                       INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    area_id                  INT UNSIGNED NOT NULL,
    total_customers          INT UNSIGNED DEFAULT 0,
    total_appointments       INT UNSIGNED DEFAULT 0,
    total_revenue_kwd        DECIMAL(10,3) DEFAULT 0.000,
    avg_spend_per_customer   DECIMAL(10,3) DEFAULT 0.000,
    top_service              VARCHAR(200),
    top_category             VARCHAR(100),
    analyzed_at              TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_area_rec FOREIGN KEY (area_id) REFERENCES areas (area_id),
    INDEX idx_area_revenue (total_revenue_kwd)
);

-- ============================================================
-- SEED DATA - Service Categories (12 from CSV)
-- ============================================================

INSERT INTO service_categories (category_name) VALUES
('Hair Colour'),
('Eyebrows And Face'),
('Nail Care'),
('Shera And Waxing'),
('Facial'),
('Hamam Magrabe'),
('Hair Services'),
('Body Massage'),
('Eye Treatment'),
('Nail Design'),
('Hair Washing'),
('Others');

-- ============================================================
-- END OF SCHEMA
-- ============================================================
