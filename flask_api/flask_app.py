# Simple API for fetching binary images to pico ePaper weather station.
# By Frederik Andersen
#
# This API is retired. The icons are now static files on weather.fran.no.
# Old weather stations still call this API, so it always returns an
# "update" notice icon. The notice is drawn where tomorrow's icon used to be.

from flask import Flask, redirect, send_from_directory

app = Flask(__name__)

@app.route('/')
def human_interaction():
    return redirect("https://github.com/frederik-andersen")

@app.route('/api/')
def get_file():
    # Ignore the requested icon and always send the notice.
    return send_from_directory('weather_binaries', 'update_notice.bin')
