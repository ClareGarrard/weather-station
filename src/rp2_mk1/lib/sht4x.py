"""Functions for the SHT4x high-accuracy temperature and humidity boards."""

from micropython_sht4x import sht4x


def read_temperature_and_humidity(i2c):
    """Read temperature and humidity from the SHT4x sensor."""
    try:
        sht = sht4x.SHT4X(i2c)
        sht.temperature_precision = sht4x.HIGH_PRECISION
        temperature, relative_humidity = sht.measurements
        temperature = round(temperature, 2)
        relative_humidity = round(relative_humidity, 2)
    except Exception as e:
        print("Error reading SHT4x sensor:", e)
        temperature = None
        relative_humidity = None

    return temperature, relative_humidity
