from src.server import db

TEST_DATA_MIN = {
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
TEST_DATA_MAX = {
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


class TestIndex:
    def test_get_index_ok(self, client):
        # an initial row of data is required to render the page
        db.add_data(*TEST_DATA_MAX.values())

        response = client.get("/")
        assert response.status_code == 200


class TestLegacy:
    def test_get_legacy_ok(self, client):
        # an initial row of data is required to render the page
        db.add_data(*TEST_DATA_MAX.values())

        response = client.get("/legacy")
        assert response.status_code == 200


class TestData:
    def test_post_min_data_accepted(self, client):
        response = client.post(
            "/data",
            json={
                "timestamp": "2012-01-02 12:34:56",
                "temperature": 23,
                "pressure": 102345,
                "humidity": 45,
                "air_quality": 678,
                "e_co2": 0,
            },
        )
        assert response.status_code == 200

        latest_data = db.retrieve_data()
        assert next(latest_data) == {
            "timestamp": "2012-01-02 12:34:56",
            "sensor_uid": None,
            "location": None,
            "temperature": 23.0,
            "pressure": 102345,
            "humidity": 45,
            "air_quality": 678,
            "eCO2": 0,
            "co2": None,
        }

    def post_max_data_accepted(self, client):
        response = client.post(
            "/data/data",
            json={
                "timestamp": "2012-01-02 12:34:56",
                "sensor_uid": "abcdef0123456789",
                "location": 12,
                "temperature": 23,
                "pressure": 102345,
                "humidity": 45,
                "air_quality": 678,
                "e_co2": 0,
                "co2": 910,
            },
        )
        assert response.status_code == 200

        latest_data = db.retrieve_data()
        assert latest_data == {
            "timestamp": "2012-01-02 12:34:56",
            "sensor_uid": "abcdef0123456789",
            "location": 12,
            "temperature": 23,
            "pressure": 102345,
            "humidity": 45,
            "air_quality": 678,
            "e_co2": 0,
            "co2": 910,
        }


class TestAPIData:
    def test_get_api_data_min_ok(self, client):
        db.add_data(*TEST_DATA_MIN.values())

        response = client.get("/api/data")
        assert response.status_code == 200

        assert response.json == {
            "timestamp": "2012-01-02 12:34:56",
            "sensor_uid": None,
            "location": None,
            "absolute_humidity": 9.2,
            "air_quality": 678,
            "co2": None,
            "dew_point": 10.0,
            "eCO2": 0,
            "humidity": 45,
            "pressure": 1023.45,
            "temperature": 23.0,
        }

    def test_get_api_data_max_ok(self, client):
        db.add_data(*TEST_DATA_MAX.values())

        response = client.get("/api/data")
        assert response.status_code == 200

        assert response.json == {
            "timestamp": "2012-01-02 12:34:56",
            "sensor_uid": "abcdef0123456789",
            "location": 12,
            "absolute_humidity": 9.2,
            "air_quality": 678,
            "co2": 910,
            "dew_point": 10.0,
            "eCO2": 0,
            "humidity": 45,
            "pressure": 1023.45,
            "temperature": 23.0,
        }
