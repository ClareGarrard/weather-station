import random
from datetime import datetime

import pytest


@pytest.fixture
def timestamp():
    return datetime.now().isoformat(sep=" ", timespec="seconds")


@pytest.fixture
def sensor_uid():
    """Return a random hex from 0x0 to 0xffff"""
    return hex(random.randint(0, 2**16))


@pytest.fixture
def least_data(timestamp):
    return {
        "timestamp": timestamp,
        "sensor_uid": None,
        "location": None,
        "temperature": 23,
        "pressure": 102345,
        "humidity": 45,
        "air_quality": 678,
        "eCO2": 0,
        "co2": None,
    }


@pytest.fixture
def most_data(timestamp, sensor_uid):
    return {
        "timestamp": timestamp,
        "sensor_uid": sensor_uid,
        "location": 12,
        "temperature": 23.0,
        "pressure": 102345,
        "humidity": 45,
        "air_quality": 678,
        "eCO2": 0,
        "co2": 910,
    }


@pytest.fixture
def known_uid_data(timestamp, sensor_uid):
    return {
        "timestamp": timestamp,
        "sensor_uid": "known",
        "location": 34,
        "temperature": 12.3,
        "pressure": 99999,
        "humidity": 67,
        "air_quality": 999,
        "eCO2": 0,
        "co2": 123,
    }


@pytest.fixture
def downstairs_data(timestamp, sensor_uid):
    return {
        "timestamp": timestamp,
        "sensor_uid": sensor_uid,
        "location": 12,
        "temperature": 23.0,
        "pressure": 102345,
        "humidity": 45,
        "air_quality": 678,
        "eCO2": 0,
        "co2": 910,
    }


@pytest.fixture
def upstairs_data(timestamp, sensor_uid):
    return {
        "timestamp": timestamp,
        "sensor_uid": sensor_uid,
        "location": 34,
        "temperature": 12.3,
        "pressure": 99999,
        "humidity": 67,
        "air_quality": 999,
        "eCO2": 0,
        "co2": 123,
    }
