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
    print(f"{found['food']['name']}, US dollars a {found['unit']}, {len(rows)} countries, the middle one {found['median_usd']}\n")
    for r in rows:
        print(f"{r['rank']:>4}  {r['name']:<32} {r['per_unit']['usd']:>8.2f}  {r['month']}  {r['kind']}")
