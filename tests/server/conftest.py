import pytest

from src.server import create_app
from src.server.db import close_db, init_db
from tests.server.fixtures.data import data_with_fewest_fields, data_with_most_fields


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
