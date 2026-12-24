"""Functions for the DPS310 pressure measurement board."""

from micropython_dps310 import dps310

def init(i2c):
    """Initialize the sensor."""
    try:
        dps = dps310.DPS310(i2c)
        dps._temperature_external_source = 1
    except Exception as e:
        print("Error initializing the DPS310 sensor:", e)
        dps = None

    return dps


def read_pressure(dps):
    """Read pressure from the DPS310 sensor."""
    try:
        # Wait for the sensor to stabilise
        dps._wait_pressure_ready()

        raw_pressure = dps.pressure  # in hPa
        pressure = round(raw_pressure * 100)  # in Pa
    except Exception as e:
        print("Error reading DPS310 sensor:", e)
        pressure = None

    return pressure
