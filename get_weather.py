#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
A script to fetch weather data from the Open-Meteo API.
"""

import requests

def get_weather_data(latitude, longitude):
    """
    Fetches weather data from the Open-Meteo API for a given location.
    """
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,wind_speed_10m",
    }
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()  # Raise an exception for bad status codes
        print("Successfully fetched weather data.")
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching weather data: {e}")
        return None

def display_weather(data, location_name):
    """
    Parses and displays the current weather data in a user-friendly format.
    """
    if not data or 'current' not in data or 'current_units' not in data:
        print(f"Could not retrieve valid weather data for {location_name}.")
        return

    print(f"Current weather in {location_name}:")

    current_weather = data['current']
    units = data['current_units']

    temp = current_weather.get('temperature_2m')
    temp_unit = units.get('temperature_2m')

    wind_speed = current_weather.get('wind_speed_10m')
    wind_speed_unit = units.get('wind_speed_10m')

    if temp is not None and temp_unit is not None:
        print(f"  Temperature: {temp}{temp_unit}")
    else:
        print("  Temperature data not available.")

    if wind_speed is not None and wind_speed_unit is not None:
        print(f"  Wind Speed: {wind_speed} {wind_speed_unit}")
    else:
        print("  Wind Speed data not available.")

if __name__ == "__main__":
    # Using Berlin, Germany as the example location
    location_name = "Berlin"
    lat_berlin = 52.52
    lon_berlin = 13.41
    weather_data = get_weather_data(lat_berlin, lon_berlin)
    if weather_data:
        display_weather(weather_data, location_name)
