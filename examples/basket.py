"""What a basket of food costs in two or more countries, and what is missing from it.

Run: FOOD_API_KEY=... python examples/basket.py staples GB FR
"""

import sys

from foodapi import APIError, Client

name, countries = (sys.argv[1], sys.argv[2:]) if len(sys.argv) > 2 else ("staples", ["GB", "FR"])
with Client() as food:
    try:
        found = food.baskets.get(name, countries)
    except APIError as e:
        sys.exit(str(e))
    basket = found["basket"]
    print(f"{basket['name']}, {basket['days']} days for {basket['people']}, {found['month']}")
    for c in found["countries"]:
        usd = c["total"]["usd"]
        print(f"\n{c['name']}: {c['total']['local']:.2f} {c['currency']}" + (f", {usd:.2f} US dollars" if usd is not None else ""))
        for line in c["lines"]:
            used = f" (as {line['used']['name']})" if line["stand_in"] else ""
            print(f"  {line['quantity']:>6} {line['unit']:<6} {line['food']['name']}{used}: {line['cost']:.2f}")
        if c["missing"]:
            print("  no price for", ", ".join(m["food"]["name"] for m in c["missing"]))
