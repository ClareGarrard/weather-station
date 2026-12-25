DROP TABLE IF EXISTS weather;

CREATE TABLE weather (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  timestamp TIMESTAMP NOT NULL,
  sensor_uid TEXT,
  -- Location of the sensor as an 8 bit integer.
  -- Spiral round and up from the front door:
  -- -----------------------------------------------
  -- | BITS 7 - 4 |  BIT 3 |    BIT 2 | BITS 1 - 0 |
  -- -----------------------------------------------
  -- | NOT IN USE | !DEBUG | UPSTAIRS |      ROOMS |
  -- -----------------------------------------------
  location INTEGER,
  temperature REAL,
  pressure INTEGER,
  humidity INTEGER,
  air_quality INTEGER,
  eCO2 INTEGER,
  co2 INTEGER
);
