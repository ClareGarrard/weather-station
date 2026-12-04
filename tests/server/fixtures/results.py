import pytest


@pytest.fixture
def least_result(least_data):
    return least_data | {
        "pressure": least_data["pressure"] / 100,
        "absolute_humidity": 9.2,
        "dew_point": 10.0,
    }


@pytest.fixture
def most_result(most_data):
    return most_data | {
        "pressure": most_data["pressure"] / 100,
        "absolute_humidity": 9.2,
        "dew_point": 10.0,
    }


@pytest.fixture
def downstairs_result(downstairs_data):
    return downstairs_data | {
        "pressure": downstairs_data["pressure"] / 100,
        "absolute_humidity": 9.2,
        "dew_point": 10.0,
    }


@pytest.fixture
def upstairs_result(upstairs_data):
    return upstairs_data | {
        "pressure": upstairs_data["pressure"] / 100,
        "absolute_humidity": 9.2,
        "dew_point": 10.0,
    }


@pytest.fixture
def known_uid_result(known_uid_data):
    return known_uid_data | {
        "pressure": known_uid_data["pressure"] / 100,
        "absolute_humidity": 7.3,
        "dew_point": 6.3,
    }
