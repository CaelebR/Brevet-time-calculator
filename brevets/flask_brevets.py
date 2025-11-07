"""
Replacement for RUSA ACP brevet time calculator
(see https://rusa.org/octime_acp.html)

"""

import flask
from flask import request
import arrow  # Replacement for datetime, based on moment.js
import acp_times  # Brevet time calculations
import config

import logging

###
# Globals
###
app = flask.Flask(__name__)
CONFIG = config.configuration()
app.secret_key = CONFIG.SECRET_KEY

###
# Pages
###


@app.route("/")
@app.route("/index")
def index():
    app.logger.debug("Main page entry")
    return flask.render_template('calc.html')


@app.errorhandler(404)
def page_not_found(error):
    app.logger.debug("Page not found")
    flask.session['linkback'] = flask.url_for("index")
    return flask.render_template('404.html'), 404


###############
#
# AJAX request handlers
#   These return JSON, rather than rendering pages.
#
###############
@app.route("/_calc_times")
def _calc_times():
    """
    Calculates open/close times from kilometers, using rules
    described at https://rusa.org/octime_alg.html.
    Expects URL-encoded arguments: km (distance), distance (brevet distance),
    begin_date, and begin_time.
    """
    app.logger.debug("Got a JSON request")
    
    km = request.args.get('km', type=float)
    distance = request.args.get("distance", type=int)
    date_str = request.args.get("begin_date")
    time_str = request.args.get("begin_time")
    
    app.logger.debug(f"km={km}, distance={distance}, date={date_str}, time={time_str}")
    
    brevet_start = arrow.get(f"{date_str} {time_str}", "YYYY-MM-DD HH:mm").replace(microsecond=0, tzinfo='UTC').isoformat()
    
    open_time_str = acp_times.open_time(km, distance, brevet_start)
    close_time_str = acp_times.close_time(km, distance, brevet_start)
    
    result = {"open": open_time_str, "close": close_time_str}
    return flask.jsonify(status="success", result=result)

#############

app.debug = CONFIG.DEBUG
if app.debug:
    app.logger.setLevel(logging.DEBUG)

if __name__ == "__main__":
    print("Opening for global access on port {}".format(CONFIG.PORT))
    app.run(port=CONFIG.PORT, host="0.0.0.0")
