"""Functions for the DPS310 pressure measurement board."""

from machine import I2C, Pin
from micropython_dps310 import dps310

i2c = I2C(0, sda=Pin(4), scl=Pin(5))


def read_pressure():
    """Read pressure from the DPS310 sensor."""
    try:
        dps = dps310.DPS310(i2c)
        dps.pressure_oversample = dps310.SAMPLE_PER_SECOND_128
        dps.pressure_rate = dps310.RATE_128_HZ
        dps.temperature_oversample = dps310.SAMPLE_PER_SECOND_128
        dps.temperature_rate = dps310.RATE_128_HZ
        dps.mode = dps310.ONE_PRESSURE

        # Wait for the sensor to stabilise
        dps._wait_pressure_ready()

        raw_pressure = dps.pressure  # in hPa
        pressure = round(raw_pressure * 100)  # in Pa
    except Exception as e:
        print("Error reading DPS310 sensor:", e)
        pressure = None

    return pressure
