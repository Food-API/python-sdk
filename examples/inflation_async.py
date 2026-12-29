"""Food inflation of several countries at once.

Run: FOOD_API_KEY=... python examples/inflation_async.py GB US BR
"""

import asyncio
import sys

from foodapi import APIError, AsyncClient


async def main(countries: list[str]) -> None:
    async with AsyncClient() as food:
        found = await asyncio.gather(*(food.inflation.get(c) for c in countries), return_exceptions=True)
    for code, x in zip(countries, found):
        if isinstance(x, APIError):
            print(f"{code}: {x}")
        elif isinstance(x, BaseException):
            raise x
        else:
            print(f"{x['country']['name']:<24} {x['y1']}% in a year, {x['month']}, {x['quality']}")


asyncio.run(main(sys.argv[1:] or ["GB", "US", "BR"]))
