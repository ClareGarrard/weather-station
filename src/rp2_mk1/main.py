"""
Send environmental data from the connected sensors to the server.

The server address and update period are defined as constants
at the beginning of the script and should be changed as required.

After sending the data, the script will enter deep sleep mode for the specified
period, before waking up and running the main.py script again.
"""

import errno
import time

import urequests
from lib import dps310, hardware, pico, scd4x, sht4x

SERVER = "http://raspberrypi.local"
UPDATE_PERIOD = 60  # seconds


def send_payload(payload):
    """Send payload to server."""
    headers = {"Content-Type": "application/json"}

    try:
        # Send data to the server
        pico.led.on()
        response = urequests.post(url=SERVER + "/data", headers=headers, json=payload)
        response.close()
        pico.led.off()
        print("Payload successfully sent")
    except OSError as e:
        if e.errno == errno.ECONNABORTED:
            print("Connection aborted (ECONNABORTED)")
            print("Server not found")
        else:
            print("Error sending payload:", e)
    except Exception as e:
        print("Error sending payload:", e)


def main():
    credentials = pico.wifi_credentials()
    wlan = pico.connect_to_wifi(*credentials)
    i2c = hardware.init_i2c()

    dps = dps310.init(i2c)

    scd = scd4x.SCD4X(i2c)
    scd.start_low_power_periodic_measurement()

    time.sleep(1)  # give readings a chance to stabilise

    while True:
        start_time = time.ticks_ms()

        while wlan.isconnected() is False:
            wlan = pico.connect_to_wifi(*credentials)

        sensor_uid = pico.hardware_uid()
        location = hardware.read_location()
        temperature, relative_humidity = sht4x.read_temperature_and_humidity(i2c)
        pressure = dps310.read_pressure(dps)
        co2 = scd.co2

        print("Temps:", temperature, scd.temperature, dps.temperature)
        print("Humid:", relative_humidity, scd.relative_humidity)

        payload = {
            "sensor_uid": sensor_uid,
            "location": location,
            "temperature": temperature,
            "humidity": relative_humidity,
            "pressure": pressure,
            "co2": co2,
        }

        print(payload)

        #  filter None values from payload
        payload = {key: value for key, value in payload.items() if value is not None}

        send_payload(payload)

        end_time = time.ticks_ms()
        time_taken = time.ticks_diff(end_time, start_time)
        time_sleep = max(UPDATE_PERIOD * 1000 - time_taken, 0)

        print("Going to sleep for", time_sleep, "milliseconds")
        time.sleep_ms(time_sleep)


if __name__ == "__main__":
    main()
