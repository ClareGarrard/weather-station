import pytest
from freezegun import freeze_time

from src.server import db


class TestAddData:
    def test_add_data_succeeds(self, client):
        db.add_data(
            {
                "timestamp": "2012-01-02 12:34:56",
                "sensor_uid": "abcdef0123456789",
                "location": 12,
                "temperature": 23,
                "pressure": 102345,
                "humidity": 45,
                "air_quality": 678,
                "eCO2": 0,
                "co2": 910,
            }
        )

        latest_data = next(db.retrieve_data())
        assert latest_data == {
            "timestamp": "2012-01-02 12:34:56",
            "sensor_uid": "abcdef0123456789",
            "location": 12,
            "temperature": 23,
            "pressure": 102345,
            "humidity": 45,
            "air_quality": 678,
            "eCO2": 0,
            "co2": 910,
        }

    @freeze_time("2012-01-14 12:00:01")
    def test_add_data_no_timestamp_succeeds(self, client):
        db.add_data(
            {
                "sensor_uid": "abcdef0123456789",
                "location": 12,
                "temperature": 23,
                "pressure": 102345,
                "humidity": 45,
                "air_quality": 678,
                "eCO2": 0,
                "co2": 910,
            }
        )

        latest_data = next(db.retrieve_data())
        assert latest_data == {
            "timestamp": "2012-01-14 12:00:01",
            "sensor_uid": "abcdef0123456789",
            "location": 12,
            "temperature": 23,
            "pressure": 102345,
            "humidity": 45,
            "air_quality": 678,
            "eCO2": 0,
            "co2": 910,
        }

    def test_add_data_extra_fields(self, client):
        with pytest.raises(AssertionError):
            db.add_data(
                {
                    "timestamp": "2012-01-02 12:34:56",
                    "temperature": 23,
                    "humidity": 45,
                    "extra1": 12,
                    "extra2": 34,
                }
            )
