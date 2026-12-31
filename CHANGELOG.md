# Changelog

All notable changes to `foodapi` are listed here. Versions follow [Semantic Versioning](https://semver.org).

## 2.1.0

- `prices.food_countries_series`: one food per kilo month by month in every country.
- `inflation.foods`: the part every food has in a country's figure, month by month.
- `ingredients.seasons_countries`: the cheapest and dearest months of an ingredient in every country.
- `search.find`: foods, products, shops, markets, restaurants and dishes by name, misspelt or not.
- The example `one_food_everywhere.py` no longer stops at a country without a price in dollars.

## 2.0.0

The API took options away from 45 calls and gave new ones to nine, and the client follows it.

- **Removed**, because the API refuses them or no longer looks at them: `region` on `prices.list`, `prices.latest`, `prices.food`, `prices.changes` and `prices.new`; `month` and `currency` on many of the `analysis`, `delivery` and `wholesale` calls; and single options elsewhere. Code that passes one gets a `TypeError` that names it.
- For one item in every region of a country, use `prices.regions("tomatoes-raw", "IN")`.
- **Added:** `grade` on `prices.list`, `prices.latest` and `prices.series`, `restate` on `prices.series`, pack size and `brand` on `prices.food_countries`, `cities` on `prices.per_kg`, `group` on `inflation.regions`, `kind` and months on `foods.get`, `every` and `date` on `wholesale.prices`, and `q` and `sort` on `restaurants.list`.

## 1.0.0

The first release, with 110 endpoints of the [Food API](https://foodapi.net).

- `Client` and `AsyncClient`, with the same resources and calls.
- `items()` and `pages()` follow every page.
- Retries for server errors and lost connections. A spent quota is never retried.
- One exception for each kind of error, with the API's code, message and a link to its documentation.
- Fully typed. One dependency, httpx.
