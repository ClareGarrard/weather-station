DROP TABLE IF EXISTS weather;

CREATE TABLE weather (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  timestamp TIMESTAMP NOT NULL,
  sensor_uid TEXT,
  -- location of the sensor as an 8 bit integer:
  -- bits 7-4: reserved for future use
  -- bit 3: 0=debug 1=in-use
  -- bit 2: 0=starboard 1=port (right-hand rule)
  -- bit 1: 0=back 1=front
  -- bit 0: 0=downstairs 1=upstairs
  location INTEGER,
  temperature REAL NOT NULL,
  pressure INTEGER NOT NULL,
  humidity INTEGER NOT NULL,
  air_quality INTEGER NOT NULL,
  eCO2 INTEGER NOT NULL,
  co2 INTEGER
);
