import pytest


@pytest.fixture
def data_with_fewest_fields():
    return {
        "timestamp": "2012-01-02 12:34:56",
        "sensor_uid": None,
        "location": None,
        "temperature": 23,
        "pressure": 102345,
        "humidity": 45,
        "air_quality": 678,
        "e_co2": 0,
        "co2": None,
    }


@pytest.fixture
def data_with_most_fields():
    return {
        "timestamp": "2012-01-02 12:34:56",
        "sensor_uid": "abcdef0123456789",
        "location": 12,
        "temperature": 23.0,
        "pressure": 102345,
        "humidity": 45,
        "air_quality": 678,
        "eCO2": 0,
        "co2": 910,
    }
