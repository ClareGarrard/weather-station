from src.server import db


class TestIndex:
    def test_get_index_ok(self, client, most_data):
        # an initial row of data is required to render the page
        db.add_data(*most_data.values())

        response = client.get("/")
        assert response.status_code == 200


class TestLegacy:
    def test_get_legacy_ok(self, client, most_data):
        # an initial row of data is required to render the page
        db.add_data(*most_data.values())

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
    def test_get_api_data_min_ok(self, client, least_data, least_result):
        db.add_data(*least_data.values())

        response = client.get("/api/data")
        assert response.status_code == 200
        assert response.json == least_result

    def test_get_api_data_max_ok(self, client, most_data, most_result):
        db.add_data(*most_data.values())

        response = client.get("/api/data")
        assert response.status_code == 200
        assert response.json == most_result

    def test_get_api_data_by_sensor_uid(self, client, most_data, known_uid_data, known_uid_result):
        db.add_data(*most_data.values())
        db.add_data(*known_uid_data.values())

        response = client.get("/api/data?sensor_uid=known")
        assert response.status_code == 200
        assert response.json == known_uid_result

    def test_get_api_data_by_location(
        self, client, upstairs_data, downstairs_data, downstairs_result
    ):
        db.add_data(*upstairs_data.values())
        db.add_data(*downstairs_data.values())

        response = client.get("/api/data?location=12")
        assert response.status_code == 200
        assert response.json == downstairs_result
