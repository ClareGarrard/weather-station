import pytest

from src.server import create_app
from src.server.db import close_db, init_db
from tests.server.fixtures.data import (
    downstairs_data,
    known_uid_data,
    least_data,
    most_data,
    sensor_uid,
    timestamp,
    upstairs_data,
)
from tests.server.fixtures.results import (
    downstairs_result,
    known_uid_result,
    least_result,
    most_result,
    upstairs_result,
)


@pytest.fixture()
def app():
    app = create_app(
        test_config={
            "TESTING": True,
            "DATABASE": ":memory:",
        }
    )

    with app.app_context():
        init_db()
        yield app
        close_db()


@pytest.fixture()
def client(app):
    return app.test_client()


@pytest.fixture()
def runner(app):
    return app.test_cli_runner()
