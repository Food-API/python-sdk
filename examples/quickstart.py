"""The newest food prices of a country. Works on the free key, for a country it has.

Run: FOOD_API_KEY=... python examples/quickstart.py GB
"""

import sys

from foodapi import APIError, Client

country = sys.argv[1] if len(sys.argv) > 1 else "GB"
with Client() as food:
    try:
        for row in food.prices.latest(country).items(max=25):
            price, year = row["price"], row["change"]["y1"]
            move = "" if year is None else f"{year:+.1f}% in a year"
            print(f"{row['item']['name'][:44]:<44} {price['local']:>12,.2f} {price['currency']}  {row['month']}  {move}")
    except APIError as e:
        sys.exit(str(e))
