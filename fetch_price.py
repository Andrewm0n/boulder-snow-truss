"""Download the current lumber price once, save it, and read it back."""
import datetime
import os
import pandas as pd
import requests
from params import LUMBER_PRICE_FALLBACK

URL = "https://query1.finance.yahoo.com/v8/finance/chart/LBR=F"    # CME lumber futures quote


def fetch_price():
    """Save the latest lumber futures price, converted from $ per 1000 board feet to $ per board foot."""
    reply = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"}, timeout=30).json()
    per_thousand = reply["chart"]["result"][0]["meta"]["regularMarketPrice"]
    os.makedirs("data", exist_ok=True)
    today = str(datetime.date.today())
    pd.DataFrame({"date": [today], "usd_per_board_foot": [per_thousand / 1000]}).to_csv(
        "data/lumber_price.csv", index=False)
    with open("data/price_provenance.txt", "w") as f:
        f.write(f"source: {URL}\n(Yahoo Finance quote for CME lumber futures, a wholesale mill price)\n")
        f.write(f"fetched: {today}\n")


def lumber_price():
    """Saved lumber price ($ per board foot), or the fallback in params.py if none is saved."""
    if not os.path.exists("data/lumber_price.csv"):
        return LUMBER_PRICE_FALLBACK
    return pd.read_csv("data/lumber_price.csv")["usd_per_board_foot"].iloc[-1]


if __name__ == "__main__":
    fetch_price()
    print(f"Saved. Lumber price: ${lumber_price():.3f} per board foot")
