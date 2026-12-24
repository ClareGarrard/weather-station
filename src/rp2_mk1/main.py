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
from machine import deepsleep

def main():
    start_time = time.ticks_ms()

    SERVER = "http://raspberrypi.local"
    UPDATE_PERIOD = 60  # seconds

    credentials = pico.wifi_credentials()
    wlan = pico.connect_to_wifi(*credentials)
    i2c = hardware.init_i2c()

    scd = scd4x.SCD4X(i2c)
    scd.start_periodic_measurement()
    while scd.data_ready is False:
        time.sleep(1)
    co2 = scd.co2

    sensor_uid = pico.hardware_uid()
    location = hardware.read_location()
    temperature, relative_humidity = sht4x.read_temperature_and_humidity(i2c)
    pressure = dps310.read_pressure(i2c)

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

    headers = {"Content-Type": "application/json"}

    try:
        # Send data to the server
        response = urequests.post(url=SERVER + "/data", headers=headers, json=payload)
        response.close()
        print("Payload successfully sent")
    except OSError as e:
        if e.errno == errno.ECONNABORTED:
            print("Connection aborted (ECONNABORTED)")
            print("Server not found")
        else:
            print("Error sending payload:", e)
    except Exception as e:
        print("Error sending payload:", e)
        print("could not connect (status = " + str(wlan.status()) + ")")

    pico.deactivate_wifi(wlan)

    end_time = time.ticks_ms()
    time_taken = time.ticks_diff(end_time, start_time)
    time_sleep = UPDATE_PERIOD * 1000 - time_taken

    print("Going to sleep for", time_sleep, "seconds")
    deepsleep(time_sleep)

if __name__ == '__main__':
    main()
