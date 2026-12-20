import sqlite3
from datetime import datetime
from typing import Any, Generator

import click
from flask import current_app, g

# columns in database, used for input validation
COLUMNS = {
    "timestamp",
    "sensor_uid",
    "location",
    "temperature",
    "pressure",
    "humidity",
    "air_quality",
    "eCO2",
    "co2",
}


def init_db():
    """Initialise empty SQL database. Will overwrite an existing database."""
    db = get_db()

    with current_app.open_resource("schema.sql") as f:
        db.executescript(f.read().decode("utf8"))


def get_db():
    """
    Connect to the application's configured database.

    The connection is unique for each request and will be reused if this is called again.
    """
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"], detect_types=sqlite3.PARSE_DECLTYPES)
        g.db.row_factory = sqlite3.Row

    return g.db


def close_db(e=None):
    """If this request connected to the database, close the connection."""
    db = g.pop("db", None)

    if db is not None:
        db.close()


def add_data(data):
    """
    Add data to database.

    Confirms column names before writing.
    """
    extra_fields = set(data.keys()) - COLUMNS
    assert (
        len(extra_fields) == 0
    ), f"extra fields {', '.join(extra_fields)} not available in database"

    timestamp = data.get("timestamp", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    data_without_timestamp = {key: value for key, value in data.items() if key != "timestamp"}

    db = get_db()
    db.execute(
        f"INSERT INTO weather (timestamp,{', '.join(data_without_timestamp.keys())})"
        f" VALUES (?{', ?' * len(data_without_timestamp)});",
        (timestamp, *data_without_timestamp.values()),
    )
    db.commit()


def retrieve_data(sensor_uid=None, location=None, limit=1) -> Generator[dict[str, Any], None, None]:
    db = get_db()
    if sensor_uid is not None:
        assert sensor_uid.isalnum(), "sensor-uid must be alpha-numerical"
    sensor_filter = f"sensor_uid == '{sensor_uid}'" if sensor_uid is not None else None
    location_filter = f"location == {int(location)}" if location is not None else None
    filters = [sensor_filter, location_filter]
    filter_clause = ""
    if any(filters):
        filter_clause = "WHERE " + " AND ".join(f for f in filters if f is not None)
    rows = db.execute(
        f"SELECT cast(timestamp as text) as timestamp, sensor_uid, location, temperature, pressure, humidity, air_quality, eCO2, co2"
        f" FROM weather"
        f" {filter_clause}"
        f" ORDER BY timestamp DESC"
        f" LIMIT {limit};"
    ).fetchall()

    # convert timestamp to ISO format
    for row in rows:
        record = dict(row)
        record["timestamp"] = record["timestamp"].replace("/", "-")

        # remove any values that are None
        valid_record = { key:value for key, value in record.items() if value is not None }

        # return a generator of row dictionaries
        yield valid_record


@click.command("init-db")
def init_db_command():
    """Clear the existing data and create new tables."""
    init_db()
    click.echo("Initialized the database.")


def init_app(app):
    """
    Register database functions with the Flask app.

    This is called by the application factory.
    """
    app.teardown_appcontext(close_db)
    app.cli.add_command(init_db_command)
