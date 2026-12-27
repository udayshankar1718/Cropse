CREATE TABLE users (
 id BIGSERIAL PRIMARY KEY,
 name VARCHAR(120) NOT NULL,
 plot_number VARCHAR(80) UNIQUE NOT NULL,
 password_hash VARCHAR(255) NOT NULL,
 language VARCHAR(10) DEFAULT 'en',
 created_at TIMESTAMPTZ DEFAULT NOW()
);
CREATE TABLE crop_records (
 id BIGSERIAL PRIMARY KEY,
 user_id BIGINT NOT NULL REFERENCES users(id),
 crop_name VARCHAR(100) NOT NULL,
 start_date DATE NOT NULL,
 harvest_date DATE,
 area_acres NUMERIC(10,2) NOT NULL,
 notes TEXT
);
CREATE TABLE soil_analyses (
 id BIGSERIAL PRIMARY KEY,
 user_id BIGINT NOT NULL REFERENCES users(id),
 image_path TEXT NOT NULL,
 extracted_data JSONB,
 recommendations JSONB,
 created_at TIMESTAMPTZ DEFAULT NOW()
);
CREATE TABLE disease_observations (
 id BIGSERIAL PRIMARY KEY,
 user_id BIGINT NOT NULL REFERENCES users(id),
 crop_name VARCHAR(100) NOT NULL,
 day_number INTEGER CHECK(day_number BETWEEN 1 AND 4),
 image_path TEXT NOT NULL,
 predicted_disease VARCHAR(200),
 severity VARCHAR(50),
 confidence NUMERIC,
 advice TEXT,
 created_at TIMESTAMPTZ DEFAULT NOW()
);
