"""The markets of a country, and the newest prices of one of them.

Run: FOOD_API_KEY=... python examples/market_prices.py KE
"""

import sys

from foodapi import APIError, Client

country = sys.argv[1] if len(sys.argv) > 1 else "KE"
with Client() as food:
    try:
        markets = list(food.markets.list(country).items(max=10))
        if not markets:
            sys.exit(f"No markets are held for {country}.")
        for m in markets:
            print(f"{m['id']}  {m['name']:<36} {m['foods']:>4} foods, {m['first']} to {m['last']}")
        prices = food.markets.prices(markets[0]["id"])
        print("\n" + prices["market"]["name"])
        for r in prices.items(max=20):
            print(f"  {r['date']}  {r['item']['name'][:32]:<32} {r['price']['local']:>10,.2f} {r['price']['currency']} a {r['unit']}")
    except APIError as e:
        sys.exit(str(e))
