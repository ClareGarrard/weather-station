-- Remove NOT NULL constraint from non-timestamp columns

-- Add nullable columns temperature_nullable, pressure_nullable, humidity_nullable, air_quality_nullable, eCO2_nullable
ALTER TABLE weather ADD COLUMN temperature_nullable REAL;
ALTER TABLE weather ADD COLUMN pressure_nullable INTEGER;
ALTER TABLE weather ADD COLUMN humidity_nullable INTEGER;
ALTER TABLE weather ADD COLUMN air_quality_nullable INTEGER;
ALTER TABLE weather ADD COLUMN eCO2_nullable INTEGER;

-- Copy data from columns * to *_nullable
UPDATE weather SET temperature_nullable = temperature;
UPDATE weather SET pressure_nullable = pressure;
UPDATE weather SET humidity_nullable = humidity;
UPDATE weather SET air_quality_nullable = air_quality;
UPDATE weather SET eCO2_nullable = eCO2;
W
-- Remove old columns
ALTER TABLE weather DROP COLUMN temperature;
ALTER TABLE weather DROP COLUMN pressure;
ALTER TABLE weather DROP COLUMN humidity;
ALTER TABLE weather DROP COLUMN air_quality;
ALTER TABLE weather DROP COLUMN eCO2;

-- Rename columns *_nullable to *
ALTER TABLE weather RENAME COLUMN temperature_nullable TO temperature;
ALTER TABLE weather RENAME COLUMN pressure_nullable TO pressure;
ALTER TABLE weather RENAME COLUMN humidity_nullable TO humidity;
ALTER TABLE weather RENAME COLUMN air_quality_nullable TO air_quality;
ALTER TABLE weather RENAME COLUMN eCO2_nullable TO eCO2;
