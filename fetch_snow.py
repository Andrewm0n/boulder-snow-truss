"""F1: download Boulder snow history once, save it, and read it back."""
import datetime
import os
import pandas as pd
import requests
from params import LATITUDE, LONGITUDE, START_DATE, END_DATE

URL = "https://archive-api.open-meteo.com/v1/archive"


def fetch_snow():
    """Download daily max snow depth (m) and save it with a provenance note."""
    query = {"latitude": LATITUDE, "longitude": LONGITUDE,
             "start_date": START_DATE, "end_date": END_DATE,
             "daily": "snow_depth_max", "timezone": "America/Denver"}
    daily = requests.get(URL, params=query, timeout=60).json()["daily"]
    os.makedirs("data", exist_ok=True)
    pd.DataFrame(daily).to_csv("data/snow.csv", index=False)
    with open("data/provenance.txt", "w") as f:
        f.write(f"source: {URL}\nquery: {query}\n")
        f.write(f"fetched: {datetime.datetime.now():%Y-%m-%d %H:%M}\n")


def design_depth():
    """Deepest snow (m) in the saved history: our design load."""
    return pd.read_csv("data/snow.csv")["snow_depth_max"].max()


if __name__ == "__main__":
    fetch_snow()
    print(f"Saved. Deepest snow: {design_depth():.2f} m")
