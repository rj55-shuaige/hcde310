from flask import Flask, render_template, request, redirect, url_for
import requests
import json
import os
from datetime import date, timedelta, datetime

app = Flask(__name__)

RESORTS = {
    "crystal": {
        "name": "Crystal Mountain",
        "latitude": 46.9282,
        "longitude": -121.5045,
        "station": "642:WA:SNTL",
        "station_name": "Morse Lake SNOTEL",
    },
    "stevens": {
        "name": "Stevens Pass",
        "latitude": 47.7459,
        "longitude": -121.0890,
        "station": "791:WA:SNTL",
        "station_name": "Stevens Pass SNOTEL",
    },
}

DATA_FILE = os.path.join(
    app.root_path, "data", "saved_comparisons.json"
)


# ---------- JSON Persistence ----------

def load_saved_comparisons():
    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, list):
            return data

        return []

    except (json.JSONDecodeError, OSError):
        return []


def save_comparisons(comparisons):
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)

    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(comparisons, file, indent=4)


# ---------- Comparison Helper ----------

def is_comparison_saved(comparisons, resort_a, resort_b):
    # Treat the same pair in either order as one comparison.
    target_pair = {resort_a, resort_b}

    return any(
        {
            item.get("resort_a_id"),
            item.get("resort_b_id"),
        } == target_pair
        for item in comparisons
    )


# ---------- Open-Meteo API ----------

def get_forecast(resort):
    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": resort["latitude"],
        "longitude": resort["longitude"],
        "hourly": (
            "snowfall,snow_depth,"
            "temperature_2m,wind_speed_10m"
        ),
        "forecast_days": 2,
        "timezone": "America/Los_Angeles",
    }

    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()

    weather = response.json()
    hourly = weather.get("hourly", {})

    times = hourly.get("time", [])
    snowfall = hourly.get("snowfall", [])
    snow_depth = hourly.get("snow_depth", [])
    temperatures = hourly.get("temperature_2m", [])
    winds = hourly.get("wind_speed_10m", [])

    if not times:
        return None

    now = datetime.now()
    start_index = 0

    for i, timestamp in enumerate(times):
        forecast_time = datetime.fromisoformat(timestamp)

        if forecast_time >= now:
            start_index = i
            break

    end_index = min(start_index + 24, len(times))

    snow_values = snowfall[start_index:end_index]
    depth_values = snow_depth[start_index:end_index]
    temp_values = temperatures[start_index:end_index]
    wind_values = winds[start_index:end_index]

    valid_snowfall = [
        value for value in snow_values
        if value is not None
    ]

    valid_depth = [
        value for value in depth_values
        if value is not None
    ]

    valid_temp = [
        value for value in temp_values
        if value is not None
    ]

    valid_wind = [
        value for value in wind_values
        if value is not None
    ]

    return {
        "snowfall_cm": round(sum(valid_snowfall), 1),
        "snow_depth_cm": round(valid_depth[0] * 100, 1)
        if valid_depth else None,
        "temperature_avg": round(
            sum(valid_temp) / len(valid_temp), 1
        ) if valid_temp else None,
        "wind_max": round(max(valid_wind), 1)
        if valid_wind else None,
    }


# ---------- NRCS SNOTEL API ----------

def get_latest_observation(station_triplet, element_code):
    url = (
        "https://wcc.sc.egov.usda.gov/"
        "awdbRestApi/services/v1/data"
    )

    end_date = date.today()
    begin_date = end_date - timedelta(days=7)

    params = {
        "stationTriplets": station_triplet,
        "elements": element_code,
        "duration": "DAILY",
        "beginDate": begin_date.isoformat(),
        "endDate": end_date.isoformat(),
    }

    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()

    records = response.json()

    if not records:
        return None

    station_data = records[0].get("data", [])

    for series in station_data:
        values = series.get("values", [])

        for entry in reversed(values):
            value = entry.get("value")

            if value is not None:
                return {
                    "value": value,
                    "date": entry.get("date"),
                }

    return None


def get_snotel_data(resort):
    station = resort["station"]

    snow_depth = get_latest_observation(station, "SNWD")
    swe = get_latest_observation(station, "WTEQ")

    return {
        "station_name": resort["station_name"],
        "station_triplet": station,
        "snow_depth_cm": round(
            snow_depth["value"] * 2.54, 1
        ) if snow_depth else None,
        "snow_depth_date": snow_depth["date"]
        if snow_depth else None,
        "swe_mm": round(
            swe["value"] * 25.4, 1
        ) if swe else None,
        "swe_date": swe["date"]
        if swe else None,
    }


# ---------- Routes ----------

@app.route("/")
def home():
    return render_template(
        "index.html",
        resorts=RESORTS,
        saved_comparisons=load_saved_comparisons(),
    )


@app.route("/compare", methods=["POST"])
def compare():
    resort_a = request.form.get("resort_a")
    resort_b = request.form.get("resort_b")

    saved_comparisons = load_saved_comparisons()

    # Validate resort selections.
    if resort_a not in RESORTS or resort_b not in RESORTS:
        return render_template(
            "index.html",
            resorts=RESORTS,
            saved_comparisons=saved_comparisons,
            message="Please select two valid resorts.",
        )

    if resort_a == resort_b:
        return render_template(
            "index.html",
            resorts=RESORTS,
            saved_comparisons=saved_comparisons,
            message="Please select two different resorts.",
        )

    try:
        # Fetch live forecast and snowpack data.
        forecast_a = get_forecast(RESORTS[resort_a])
        forecast_b = get_forecast(RESORTS[resort_b])

        snotel_a = get_snotel_data(RESORTS[resort_a])
        snotel_b = get_snotel_data(RESORTS[resort_b])

        if not forecast_a or not forecast_b:
            raise ValueError("Forecast data unavailable.")

    except (
        requests.RequestException,
        ValueError,
        KeyError,
        TypeError,
    ) as e:

        # Log technical errors in the server terminal.
        print("Comparison error:", repr(e))

        return render_template(
            "index.html",
            resorts=RESORTS,
            saved_comparisons=saved_comparisons,
            selected_a=RESORTS[resort_a]["name"],
            selected_b=RESORTS[resort_b]["name"],
            message=(
                "Weather or snowpack data is unavailable. "
                "Please try again."
            ),
        )

    # Check whether this pair is already saved.
    is_saved = is_comparison_saved(
        saved_comparisons,
        resort_a,
        resort_b,
    )

    return render_template(
        "index.html",
        resorts=RESORTS,
        saved_comparisons=saved_comparisons,
        resort_a_id=resort_a,
        resort_b_id=resort_b,
        selected_a=RESORTS[resort_a]["name"],
        selected_b=RESORTS[resort_b]["name"],
        data_a=forecast_a,
        data_b=forecast_b,
        snotel_a=snotel_a,
        snotel_b=snotel_b,
        is_saved=is_saved,
    )


@app.route("/save", methods=["POST"])
def save_comparison():
    resort_a = request.form.get("resort_a")
    resort_b = request.form.get("resort_b")

    # Validate submitted resort IDs.
    if resort_a not in RESORTS or resort_b not in RESORTS:
        return redirect(url_for("home"))

    if resort_a == resort_b:
        return redirect(url_for("home"))

    comparisons = load_saved_comparisons()

    # Prevent duplicate comparisons from being saved.
    if is_comparison_saved(comparisons, resort_a, resort_b):
        return render_template(
            "index.html",
            resorts=RESORTS,
            saved_comparisons=comparisons,
            message="This comparison is already saved.",
        )

    new_comparison = {
        "resort_a_id": resort_a,
        "resort_b_id": resort_b,
        "created_at": datetime.now().isoformat(
            timespec="seconds"
        ),
    }

    comparisons.append(new_comparison)
    save_comparisons(comparisons)

    return render_template(
        "index.html",
        resorts=RESORTS,
        saved_comparisons=comparisons,
        message="Comparison saved successfully!",
    )


if __name__ == "__main__":
    app.run(debug=True)