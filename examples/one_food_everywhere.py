"""One food per kilo in every country, cheapest first.

Run: FOOD_API_KEY=... python examples/one_food_everywhere.py rice
"""

import sys

from foodapi import APIError, Client

name = sys.argv[1] if len(sys.argv) > 1 else "rice"
with Client() as food:
    try:
        found = food.prices.food_countries(name)
        rows = list(found.items())
    except APIError as e:
        sys.exit(str(e))
    # A country without an exchange rate for its month has its own currency only, and no place in the order.
    ranked = [r for r in rows if r["per_unit"]["usd"] is not None]
    print(f"{found['food']['name']}, US dollars a {found['unit']}, {len(ranked)} countries, the middle one {found['median_usd']}\n")
    for n, r in enumerate(ranked, 1):
        print(f"{n:>4}  {r['name']:<32} {r['per_unit']['usd']:>8.2f}  {r['month']}  {r['kind']}")
    for r in rows:
        if r["per_unit"]["usd"] is None:
            print(f"      {r['name']:<32} {r['per_unit']['local']} {r['per_unit']['currency']}, no rate in dollars")
