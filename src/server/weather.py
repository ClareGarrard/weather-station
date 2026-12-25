from datetime import datetime, timezone
from typing import Any, Generator

from flask import Blueprint, render_template, request

from server import vapour
from server.db import add_data, retrieve_data
from server.graphs import default_graph, easy_linegraph

bp = Blueprint("weather", __name__)

# Location of the sensor as an 8 bit integer.
# Spiral round and up from the front door:
# -----------------------------------------------
# | BITS 7 - 4 |  BIT 3 |    BIT 2 | BITS 1 - 0 |
# -----------------------------------------------
# | NOT IN USE | !DEBUG | UPSTAIRS |      ROOMS |
# -----------------------------------------------
ROOM_NAMES = {
    0: "Debug | Entrance Hall",
    1: "Debug | Kitchen",
    2: "Debug | Conservatory",
    3: "Debug | Lounge",
    4: "Debug | Upper Landing",
    5: "Debug | Bathroom",
    6: "Debug | Blue Room",
    7: "Debug | Bedroom",
    8: "Entrance Hall",
    9: "Kitchen",
    10: "Conservatory",
    11: "Lounge",
    12: "Upper Landing",
    13: "Bathroom",
    14: "Blue Room",
    15: "Bedroom",
}

weather_dict = {
    "humidity": "Humidity %",
    "temperature": "Temperature C",
    "pressure": "Pressure Pa",
    "air_quality": "IAQ",
    "eCO2": "eCO2 ppm",
    "timestamp_unix_epoch": "Time",
}


def retrieve_data_extended(sensor_uid, location, limit=1) -> Generator[dict[str, Any], None, None]:
    for data in retrieve_data(sensor_uid=sensor_uid, location=location, limit=limit):
        try:
            relative_humidity = data["humidity"]
            temperature = data["temperature"]
            data["absolute_humidity"] = vapour.calc_absolute_humidity(relative_humidity, temperature)
            data["dew_point"] = vapour.calc_dew_point(relative_humidity, temperature)
            data["absolute_humidity"] = vapour.round_sig(data["absolute_humidity"], 2)
            data["dew_point"] = vapour.round_sig(data["dew_point"], 2)
        except KeyError:
            # Unable to calculate extended data, yield what is available
            pass

        yield data


@bp.app_template_filter("parse_utc_timestamp")
def parse_utc_timestamp(value: str, format="%Y-%m-%d %H:%M:%S"):
    return datetime.strptime(value, format).replace(tzinfo=timezone.utc)


@bp.app_template_filter("datetime_format")
def datetime_format(value, format="%Y-%m-%d %H:%M:%S"):
    return value.strftime(format)


@bp.route("/")
def index():
    sensor_uid = request.args.get("sensor_uid")
    location = request.args.get("location", type=int)
    title = ROOM_NAMES.get(location)
    latest_data = next(retrieve_data(sensor_uid=sensor_uid, location=location))
    return render_template("weather/index.html", title=title, latest_data=latest_data)


@bp.route("/legacy")
def legacy():
    sensor_uid = request.args.get("sensor_uid")
    location = request.args.get("location", type=int)
    title = ROOM_NAMES.get(location)
    latest_data = next(retrieve_data_extended(sensor_uid, location))
    return render_template("weather/legacy.html", title=title, latest_data=latest_data)


@bp.route("/visualise")
def visualise():
    sensor_uid = request.args.get("sensor_uid")
    location = request.args.get("location")
    latest_data = next(retrieve_data(sensor_uid=sensor_uid, location=location))
    return render_template(
        "weather/visualise.html", easy_linegraph=easy_linegraph, latest_data=latest_data
    )


@bp.route("/explore", methods=("GET",))
def explore():
    location = request.args.get("location")
    measurement_x = request.args.get("measurement_x", default="timestamp_unix_epoch")
    weather_component_y = request.args.get("weather_component_y", default="humidity")
    time_period = request.args.get("time_period", default=72)  # = 6hours (+- 12 readings/hr)
    latest_data = next(retrieve_data(location=location))
    return render_template(
        "weather/explore.html",
        weather_graph_template=easy_linegraph(
            weather_component_y,
            weather_dict[weather_component_y],
            measurement_x,
            weather_dict[measurement_x],
            limit=int(time_period),
        ),
        latest_data=latest_data,
    )


@bp.route("/analyse")
def analyse():
    return render_template("weather/analyse.html")


@bp.route("/about")
def about():
    return render_template("weather/about.html")


@bp.route("/data", methods=("POST",))
def post_data():
    data = request.get_json()
    print(data)

    if 'e_co2' in data:
        data['eCO2'] = data.pop('e_co2', None)

    add_data(data)
    return "JSON received!"


@bp.route("/api/data", methods=("GET",))
def get_data():
    sensor_uid = request.args.get("sensor_uid")
    location = request.args.get("location")
    # Get the JSON data from the SQL database
    results = next(retrieve_data_extended(sensor_uid, location))
    try:
        results["pressure"] /= 100  # convert pressure to millibars
    except KeyError:
        # pressure key not found
        pass 
    return results


@bp.route("/test_graph", methods=("GET",))
def display_graph():
    return default_graph()


@bp.route("/graph/<weather_component>")
def display_weather_data(weather_component):
    location = request.args.get("location")
    return easy_linegraph(location, weather_component, weather_dict[weather_component], limit=288)
