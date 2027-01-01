# Food API: Python client

The official Python client for the [Food API](https://foodapi.net): grocery, wholesale and menu prices by region and month, food inflation, produce markets, nutrition, ingredients, recipes, chains and restaurants. Prices come in local currency and in US dollars.

[Website](https://foodapi.net) · [Documentation](https://foodapi.net/documentation) · [Get a free key](https://foodapi.net/signup) · [Plans](https://foodapi.net/pricing) · [Support](https://foodapi.net/support)

```python
from foodapi import Client

food = Client("your key")

for row in food.prices.food_countries("rice").items(max=10):
    print(row["name"], row["per_unit"]["usd"], "dollars a kilo in", row["month"])
```

## Contents

- [What the data covers](#what-the-data-covers)
- [Install](#install)
- [Quick start](#quick-start)
- [What the free key opens](#what-the-free-key-opens)
- [Recipes](#recipes): [find anything by name](#find-anything-by-name) · [prices in a country](#prices-in-a-country) · [a price month by month](#a-price-month-by-month) · [one item in every region](#one-item-in-every-region) · [food inflation](#food-inflation) · [markets](#markets) · [a product at each grocer](#a-product-at-each-grocer) · [a basket of food](#a-basket-of-food) · [nutrition](#nutrition) · [swaps and leftovers](#swaps-and-leftovers) · [the cheapest months](#the-cheapest-months) · [chains](#chains) · [where a price is going](#where-a-price-is-going) · [pandas](#prices-into-pandas)
- [Every endpoint](#every-endpoint)
- [Paging](#paging)
- [Async](#async)
- [Errors](#errors)
- [Limits and retries](#limits-and-retries)
- [Settings](#settings)
- [Questions](#questions)

## What the data covers

| | |
|---|---|
| **Prices** | More than 160 countries, by month, and by region where it is held |
| **Food inflation** | By country, region and food group: the official figure, or one worked out from the prices |
| **Products** | Packs, sizes, brands and barcodes, with the price at each grocer |
| **Markets** | Produce and grain markets, with weekly or monthly prices |
| **Wholesale** | Trade prices across the markets of a country |
| **Foods** | Names in 14 languages, nutrition, household portions, allergens |
| **Cooking** | Ingredients, what to use instead, recipes and what they cost |
| **Eating out** | Chains and their outlets, restaurants, menus and delivery platforms |
| **Analysis** | Forecasts, usual seasons, baskets against wages, regional gaps and more |

Every price says what kind it is. `observed` was seen on a shelf, a list or a market board, `official` is a country's published average, `wholesale` is a trade price and `menu` that of a dish. These endpoints give observed and official prices unless you ask for another kind. A `modelled` price is an estimate for a place where none was seen, and comes only with `kind="modelled"`.

How much is held differs by country: `food.places.country("KE")` says it for one.

## Install

```bash
pip install git+https://github.com/Food-API/python-sdk
```

Python 3.9 or newer. The only dependency is [httpx](https://www.python-httpx.org).

## Quick start

1. Get a [free key](https://foodapi.net/signup). No card is needed.
2. Set it as `FOOD_API_KEY`, or pass it to `Client("your key")`.
3. Ask for something:

```python
from foodapi import Client

with Client() as food:
    for row in food.prices.latest("GB", limit=10):
        print(row["item"]["name"], row["price"]["local"], row["price"]["currency"], row["month"])
```

An answer behaves like the data inside it, and also tells you about the call:

```python
rice = food.foods.nutrition("rice")
rice["energy"]["kcal"]                      # in 100 g
rice.data                                   # the plain dict
rice.meta                                   # the count and the next page of a list, and notes on it
rice.rate_limit.calls_left                  # calls left this month, None when there is no limit
```

Foods, items and places go by their id, or by their name in the address, such as `rice`. There are more ready-to-run scripts in [`examples/`](examples).

## What the free key opens

The calls marked **Free** in [the table below](#every-endpoint), at 1,000 calls a month, for five countries that you choose and the last three months.

A call, a country or a month your plan does not reach raises `UpgradeRequiredError`.

## Recipes

### Find anything by name

```python
for found in food.search.find("brocoli", types=["food", "ingredient", "dish"]).items(max=5):
    print(found["type"], found["id"], found["name"], found["match_type"])
```

A misspelt name is found too, and `match_type` then says `close`. Take the `id` into any other call.

### Prices in a country

```python
for row in food.prices.latest("GB", group="cereals").items(max=20):
    print(row["item"]["name"], row["price"]["local"], row["price"]["currency"], row["month"], row["change"]["y1"])

food.prices.list("GB", month="2026-10")                         # as they stood in a month
```

`change` holds the move since the month and the year before, in percent. It is `None` where that earlier price is not held.

### A price month by month

```python
crisps = food.prices.series("potato-crisps-individual-pack", "GB")
print(crisps["item"]["name"])
for m in crisps.items(max=24):
    print(m["month"], m["price"]["local"], m["price"]["currency"])
print("no price in", crisps["gaps"])
```

### One item in every region

```python
for r in food.prices.regions("tomatoes-raw", "IN").items():
    if r["price"]:
        print(r["region"], r["name"], r["price"]["local"], r["price"]["currency"])
```

### Food inflation

```python
for row in food.inflation.list().items(max=20):
    print(row["country"]["name"], row["y1"], "percent in a year,", row["month"], row["quality"])

for m in food.inflation.history("US").items():
    print(m["month"], m["y1"], m["index"], m["foods"])
```

`foods` says how many foods a figure rests on, so look at it before you compare two months. `quality` tells the official figure from one worked out from the prices. A country and its regions can be for different months, so show `month` beside each.

Where the figure is the official one, food groups, drivers and regions can be empty lists, and the answer's `note` says why. A month that figure has not reached raises `NotFoundError`.

### Markets

```python
for market in food.markets.list("KE").items(max=5):
    print(market["name"], market["place"]["region"], market["foods"], "foods since", market["first"])

for row in food.markets.prices("mkq757x6bth2").items(max=10):
    print(row["date"], row["item"]["name"], row["price"]["local"], row["price"]["currency"], "a", row["unit"], row["kind"])
```

### A product at each grocer

```python
milk = food.items.list("milk", country="BR")[0]
print(milk["name"], milk["size"], milk["size_unit"])
for g in food.items.grocers(milk["id"], "BR").items():
    print(g["name"], g["regular"]["local"], g["regular"]["currency"], g["promotion"])
```

### A basket of food

```python
staples = food.baskets.get("staples", ["GB", "FR"])
for c in staples["countries"]:
    print(c["name"], c["total"]["local"], c["currency"], "missing:", [m["food"]["name"] for m in c["missing"]])

for line in food.baskets.cost("staples", "GB")["lines"]:
    if line["used"]:                                            # None when nothing has a price
        print(line["used"]["name"], line["quantity"], line["unit"], line["cost"], "stand-in" if line["stand_in"] else "")
```

A food without a price can be left out or have a stand-in, so look at `missing` and `stand_in` before you set two totals side by side.

### Nutrition

```python
rice = food.foods.nutrition("rice")
print(rice["energy"]["kcal"], "kcal in", rice["per"]["label"])
for n in rice["nutrients"]:
    print(n["name"], n["amount"], n["unit"])

food.foods.portions("rice")                                     # what a cup or an ounce weighs
```

### Swaps and leftovers

```python
for swap in food.ingredients.substitutes("butter")["swaps"]:
    print(swap["ingredient"]["name"], "x", swap["ratio"], swap["changes"])

for r in food.recipes.from_ingredients(["egg", "flour", "milk"]).items(max=5):
    print(r["recipe"]["name"], r["minutes"], "minutes, still needs", [m["name"] for m in r["missing"]])
```

The first search for a recipe can take some ten seconds. The client waits up to 90.

### The cheapest months

```python
for c in food.ingredients.seasons_countries("tomato", countries=["KE", "IN", "FR"]).items():
    print(c["name"], "cheapest in months", c["cheapest"], "dearest in", c["dearest"], c["strength"])
```

`strength` says how clear the season is. A country with too little history has its `reason` instead.

### Chains

```python
for chain in food.chains.list("GB").items(max=10):
    print(chain["name"], chain["type"], chain["outlets"])

for country in food.chains.get("ch8lmedmbt16")["countries"]:
    print(country["name"], country["outlets"])
```

### Where a price is going

```python
f = food.analysis.forecast("potato-crisps-individual-pack", "GB")
for m in f["months"]:
    print(m["month"], m["central"], "between", m["low"], "and", m["high"])

year = food.analysis.seasonality("potato-crisps-individual-pack", "GB")
print("dearest in", year["peak"]["name"], "cheapest in", year["trough"]["name"], year["strength"])
```

A forecast carries its own `track`: how often earlier ones came true.

### Prices into pandas

```python
import pandas as pd

df = pd.json_normalize(list(food.prices.series("potato-crisps-individual-pack", "GB").items()))
df[["month", "price.local", "price.usd"]].head(12)
```

## Every endpoint

The 114 endpoints here each link to their own page in the documentation, with every parameter. The last column is the smallest plan that opens a call, and for the analysis calls the [plans page](https://foodapi.net/pricing) says it. A country pass opens single countries in full.

### Prices

| Call | Endpoint | What it gives | Plan |
|---|---|---|---|
| `prices.list()` | [`GET /v1/prices`](https://foodapi.net/documentation/prices/search) | Prices in a country, by item, food, city, kind and month | Free |
| `prices.latest()` | [`GET /v1/prices/latest`](https://foodapi.net/documentation/prices/latest) | The newest price of each item in a country | Free |
| `prices.series()` | [`GET /v1/prices/{item}/series`](https://foodapi.net/documentation/prices/series) | One item month by month, as far back as it is held | Free |
| `prices.countries()` | [`GET /v1/prices/{item}/countries`](https://foodapi.net/documentation/prices/countries) | One item in every country, cheapest first | Free |
| `prices.countries_series()` | [`GET /v1/prices/{item}/countries/series`](https://foodapi.net/documentation/prices/countries-series) | One item month by month in several countries | Free |
| `prices.regions()` | [`GET /v1/prices/{item}/regions`](https://foodapi.net/documentation/prices/regions) | One item in every region of a country | Free |
| `prices.food()` | [`GET /v1/prices/food/{food}`](https://foodapi.net/documentation/prices/food) | Every form and pack of one food in a country | Free |
| `prices.food_countries()` | [`GET /v1/prices/food/{food}/countries`](https://foodapi.net/documentation/prices/food-countries) | One food per kilo in every country, whatever its packs | Free |
| `prices.food_countries_series()` | [`GET /v1/prices/food/{food}/countries/series`](https://foodapi.net/documentation/prices/food-countries-series) | One food per kilo month by month in every country | Free |
| `prices.per_kg()` | [`GET /v1/prices/per-kg`](https://foodapi.net/documentation/prices/per-kg) | Foods per kilo or litre, so packs of any size compare | Free |
| `prices.changes()` | [`GET /v1/prices/changes`](https://foodapi.net/documentation/prices/changes) | The biggest moves since the month before | Free |
| `prices.new()` | [`GET /v1/prices/new`](https://foodapi.net/documentation/prices/new) | Items, places and kinds seen for the first time this month | Free |
| `prices.revisions()` | [`GET /v1/prices/revisions`](https://foodapi.net/documentation/prices/revisions) | Published prices that were corrected: before, after and when | Free |

### Food inflation

| Call | Endpoint | What it gives | Plan |
|---|---|---|---|
| `inflation.list()` | [`GET /v1/inflation`](https://foodapi.net/documentation/inflation/countries) | The newest food inflation of every country | Free |
| `inflation.world()` | [`GET /v1/inflation/world`](https://foodapi.net/documentation/inflation/world) | The world and each continent | Country pass |
| `inflation.get()` | [`GET /v1/inflation/{country}`](https://foodapi.net/documentation/inflation/country) | One country, group by group, beside the official figure | Free |
| `inflation.history()` | [`GET /v1/inflation/{country}/history`](https://foodapi.net/documentation/inflation/history) | One country month by month, with its index | Free |
| `inflation.group()` | [`GET /v1/inflation/{country}/groups/{group}`](https://foodapi.net/documentation/inflation/groups) | One food group of a country month by month | Country pass |
| `inflation.drivers()` | [`GET /v1/inflation/{country}/drivers`](https://foodapi.net/documentation/inflation/drivers) | The foods that push a country up or down | Country pass |
| `inflation.foods()` | [`GET /v1/inflation/{country}/foods`](https://foodapi.net/documentation/inflation/foods) | The part every food has in a country's figure, month by month | Paid plans |
| `inflation.compare()` | [`GET /v1/inflation/{country}/compare`](https://foodapi.net/documentation/inflation/compare) | The measured figure beside the official one, month by month | Country pass |
| `inflation.food_and_fuel()` | [`GET /v1/inflation/{country}/food-and-fuel`](https://foodapi.net/documentation/inflation/food-and-fuel) | Food and fuel prices together | Free |
| `inflation.regions()` | [`GET /v1/inflation/{country}/regions`](https://foodapi.net/documentation/inflation/regions) | Each region of a country | Country pass |

### Foods

| Call | Endpoint | What it gives | Plan |
|---|---|---|---|
| `foods.list()` | [`GET /v1/foods`](https://foodapi.net/documentation/foods/search) | Foods by name in any language, group or country | Free |
| `foods.get()` | [`GET /v1/foods/{food}`](https://foodapi.net/documentation/foods/food) | One food: its names, forms and where it is priced | Free |
| `foods.nutrition()` | [`GET /v1/foods/{food}/nutrition`](https://foodapi.net/documentation/foods/nutrition) | What is in 100 g of a food | Free |
| `foods.portions()` | [`GET /v1/foods/{food}/portions`](https://foodapi.net/documentation/foods/portions) | What a cup, a spoon or a slice weighs | Free |
| `foods.groups()` | [`GET /v1/groups`](https://foodapi.net/documentation/foods/groups) | The food groups and their subgroups | Free |
| `foods.allergens()` | [`GET /v1/allergens`](https://foodapi.net/documentation/foods/allergens) | The allergens, and the foods that carry one | Free |

### Ingredients

| Call | Endpoint | What it gives | Plan |
|---|---|---|---|
| `ingredients.list()` | [`GET /v1/ingredients`](https://foodapi.net/documentation/foods/ingredients) | Ingredients by name, cuisine, allergen or diet | Free |
| `ingredients.get()` | [`GET /v1/ingredients/{id}`](https://foodapi.net/documentation/foods/ingredient) | One ingredient: allergens, uses and the foods it can be | Free |
| `ingredients.substitutes()` | [`GET /v1/ingredients/{id}/substitutes`](https://foodapi.net/documentation/foods/ingredients-substitutes) | What to use instead, how much of it, and what it costs | Kitchen |
| `ingredients.seasons()` | [`GET /v1/ingredients/{id}/seasons`](https://foodapi.net/documentation/foods/ingredients-seasons) | The months in which it is cheapest | Free |
| `ingredients.seasons_countries()` | [`GET /v1/ingredients/{id}/seasons/countries`](https://foodapi.net/documentation/foods/ingredients-seasons-countries) | Its cheapest and dearest months in every country | Free |

### Products and brands

| Call | Endpoint | What it gives | Plan |
|---|---|---|---|
| `items.list()` | [`GET /v1/items`](https://foodapi.net/documentation/foods/items) | Products by name, brand, barcode or pack | Free |
| `items.get()` | [`GET /v1/items/{item}`](https://foodapi.net/documentation/foods/item) | One product: its pack, its barcode and where it is priced | Free |
| `items.grocers()` | [`GET /v1/items/{item}/grocers`](https://foodapi.net/documentation/foods/item-grocers) | One product's price at each grocer | Free |
| `items.brands()` | [`GET /v1/brands`](https://foodapi.net/documentation/foods/brands) | Brands on the shelves | Free |
| `items.brand()` | [`GET /v1/brands/{brand}`](https://foodapi.net/documentation/foods/brand) | One brand, country by country | Free |

### Markets

| Call | Endpoint | What it gives | Plan |
|---|---|---|---|
| `markets.list()` | [`GET /v1/markets`](https://foodapi.net/documentation/markets/list) | Markets by country, region or food, or near a point | Free |
| `markets.get()` | [`GET /v1/markets/{market}`](https://foodapi.net/documentation/markets/market) | One market and the newest price of each item | Free |
| `markets.prices()` | [`GET /v1/markets/{market}/prices`](https://foodapi.net/documentation/markets/prices) | A market's prices week by week | Free |

### Wholesale

| Call | Endpoint | What it gives | Plan |
|---|---|---|---|
| `wholesale.prices()` | [`GET /v1/wholesale`](https://foodapi.net/documentation/markets/wholesale) | Wholesale prices of an item across the markets of a country | Free |
| `wholesale.list()` | [`GET /v1/wholesalers`](https://foodapi.net/documentation/markets/wholesalers) | Cash and carry chains | Free |
| `wholesale.get()` | [`GET /v1/wholesalers/{id}`](https://foodapi.net/documentation/markets/wholesaler) | One wholesaler's prices, beside the shelf price | Free |

### Grocers

| Call | Endpoint | What it gives | Plan |
|---|---|---|---|
| `grocers.list()` | [`GET /v1/grocers`](https://foodapi.net/documentation/grocers/list) | The grocers of a country | Free |
| `grocers.get()` | [`GET /v1/grocers/{grocer}`](https://foodapi.net/documentation/grocers/grocer) | One grocer: its stores and range in each country | Free |
| `grocers.products()` | [`GET /v1/grocers/{grocer}/products`](https://foodapi.net/documentation/grocers/products) | A grocer's products, with the regular and the promotion price | Data desk |
| `grocers.promotions()` | [`GET /v1/promotions`](https://foodapi.net/documentation/grocers/promotions) | What is on promotion, and how deep the cut is | Data desk |

### Chains and outlets

| Call | Endpoint | What it gives | Plan |
|---|---|---|---|
| `chains.list()` | [`GET /v1/chains`](https://foodapi.net/documentation/grocers/chains) | Chains and how many outlets they have | Free |
| `chains.get()` | [`GET /v1/chains/{chain}`](https://foodapi.net/documentation/grocers/chain) | One chain, with its outlets by region | Free |
| `chains.history()` | [`GET /v1/chains/{chain}/history`](https://foodapi.net/documentation/grocers/chains-history) | A chain's outlets month by month | Free |
| `chains.outlets()` | [`GET /v1/outlets`](https://foodapi.net/documentation/grocers/outlets) | Food outlets by region and type | Free |

### Restaurants

| Call | Endpoint | What it gives | Plan |
|---|---|---|---|
| `restaurants.list()` | [`GET /v1/restaurants`](https://foodapi.net/documentation/restaurants/list) | Restaurants by city, cuisine, type or price level | Free |
| `restaurants.get()` | [`GET /v1/restaurants/{id}`](https://foodapi.net/documentation/restaurants/restaurant) | One restaurant | Free |
| `restaurants.menu()` | [`GET /v1/restaurants/{id}/menu`](https://foodapi.net/documentation/restaurants/menu) | A restaurant's menu with prices | Free |
| `restaurants.cuisines()` | [`GET /v1/cuisines`](https://foodapi.net/documentation/restaurants/cuisines) | The cuisines of a country or city, and how many places serve them | Free |

### Dishes

| Call | Endpoint | What it gives | Plan |
|---|---|---|---|
| `dishes.list()` | [`GET /v1/dishes`](https://foodapi.net/documentation/restaurants/dishes) | Dishes by name, cuisine or course | Free |
| `dishes.get()` | [`GET /v1/dishes/{dish}`](https://foodapi.net/documentation/restaurants/dish) | One dish and what goes into it | Free |
| `dishes.prices()` | [`GET /v1/dishes/{dish}/prices`](https://foodapi.net/documentation/restaurants/dishes-prices) | What a dish costs on the menu, city by city | Free |

### Delivery

| Call | Endpoint | What it gives | Plan |
|---|---|---|---|
| `delivery.list()` | [`GET /v1/delivery`](https://foodapi.net/documentation/restaurants/delivery) | The platforms of a country | Free |
| `delivery.coverage()` | [`GET /v1/delivery/{platform}/coverage`](https://foodapi.net/documentation/restaurants/delivery-coverage) | The cities a platform serves | Free |
| `delivery.fees()` | [`GET /v1/delivery/{platform}/fees`](https://foodapi.net/documentation/restaurants/delivery-fees) | What a platform charges for delivery and service | Free |

### Recipes

| Call | Endpoint | What it gives | Plan |
|---|---|---|---|
| `recipes.list()` | [`GET /v1/recipes`](https://foodapi.net/documentation/recipes/list) | Recipes by dish, cuisine, diet or ingredient | Kitchen |
| `recipes.get()` | [`GET /v1/recipes/{id}`](https://foodapi.net/documentation/recipes/recipe) | One recipe: ingredients and steps | Kitchen |
| `recipes.cost()` | [`GET /v1/recipes/{id}/cost/{place}`](https://foodapi.net/documentation/recipes/recipe-cost) | What a recipe costs to cook in a place | Kitchen |
| `recipes.nutrition()` | [`GET /v1/recipes/{id}/nutrition`](https://foodapi.net/documentation/recipes/nutrition) | What is in a serving | Kitchen |
| `recipes.from_ingredients()` | [`GET /v1/recipes/from-ingredients`](https://foodapi.net/documentation/recipes/from-ingredients) | What can be cooked from what you have | Kitchen |

### Baskets

| Call | Endpoint | What it gives | Plan |
|---|---|---|---|
| `baskets.list()` | [`GET /v1/baskets`](https://foodapi.net/documentation/recipes/baskets) | The baskets, such as staples, and your own | Free |
| `baskets.get()` | [`GET /v1/baskets/{id}`](https://foodapi.net/documentation/recipes/basket) | One basket in each country you name | Free |
| `baskets.cost()` | [`GET /v1/baskets/{id}/cost/{place}`](https://foodapi.net/documentation/recipes/basket-cost) | One basket in a place, line by line | Free |

### Analysis

| Call | Endpoint | What it gives | Plan |
|---|---|---|---|
| `analysis.forecast()` | [`GET /v1/analysis/forecast/{item}`](https://foodapi.net/documentation/analysis/forecast) | A price in the next months, with its range | See the plans |
| `analysis.affordability()` | [`GET /v1/analysis/affordability/{country}`](https://foodapi.net/documentation/analysis/affordability) | What a basket takes of a wage | See the plans |
| `analysis.markup()` | [`GET /v1/analysis/markup/{item}`](https://foodapi.net/documentation/analysis/markup) | From the wholesale price to the shelf | See the plans |
| `analysis.shrinkflation()` | [`GET /v1/analysis/shrinkflation`](https://foodapi.net/documentation/analysis/shrinkflation) | Packs that got smaller at the same price | See the plans |
| `analysis.menu_margin()` | [`GET /v1/analysis/menu-margin/{dish}/{place}`](https://foodapi.net/documentation/analysis/menu-margin) | What a dish earns at its menu price | See the plans |
| `analysis.site_score()` | [`GET /v1/analysis/site-score/{city}`](https://foodapi.net/documentation/analysis/site-score) | How good a city is for a new kitchen | See the plans |
| `analysis.nutrition_cost()` | [`GET /v1/analysis/nutrition-cost/{place}`](https://foodapi.net/documentation/analysis/nutrition-cost) | What 1,000 kcal cost, food by food | See the plans |
| `analysis.confidence()` | [`GET /v1/analysis/confidence/{country}`](https://foodapi.net/documentation/analysis/confidence) | How far a country's figures can be trusted | See the plans |
| `analysis.dish_cost()` | [`GET /v1/analysis/dish-cost/{dish}/{place}`](https://foodapi.net/documentation/analysis/dish-cost) | What the ingredients of a dish cost in a city | See the plans |
| `analysis.movers()` | [`GET /v1/analysis/movers`](https://foodapi.net/documentation/analysis/movers) | The foods that rose and fell most this month | See the plans |
| `analysis.anomalies()` | [`GET /v1/analysis/anomalies`](https://foodapi.net/documentation/analysis/anomalies) | Prices outside their usual range | See the plans |
| `analysis.brand_premium()` | [`GET /v1/analysis/brand-premium/{brand}`](https://foodapi.net/documentation/analysis/brand-premium) | What a brand costs beside own label | See the plans |
| `analysis.promo_depth()` | [`GET /v1/analysis/promo-depth/{grocer}`](https://foodapi.net/documentation/analysis/promo-depth) | How often and how deep a grocer cuts | See the plans |
| `analysis.fx_pass_through()` | [`GET /v1/analysis/fx-pass-through/{country}`](https://foodapi.net/documentation/analysis/fx-pass-through) | How much of a currency's move reaches the shelf | See the plans |
| `analysis.market_size()` | [`GET /v1/analysis/market-size/{city}`](https://foodapi.net/documentation/analysis/market-size) | Outlets, chains and spending in a city | See the plans |
| `analysis.compare()` | [`GET /v1/analysis/compare/{item}`](https://foodapi.net/documentation/analysis/compare) | One item across countries, in dollars | See the plans |
| `analysis.seasonality()` | [`GET /v1/analysis/seasonality/{item}`](https://foodapi.net/documentation/analysis/seasonality) | The usual year of a price | See the plans |
| `analysis.volatility()` | [`GET /v1/analysis/volatility/{item}`](https://foodapi.net/documentation/analysis/volatility) | How much a price swings | See the plans |
| `analysis.delivery_premium()` | [`GET /v1/analysis/delivery-premium/{place}`](https://foodapi.net/documentation/analysis/delivery-premium) | What delivery adds to a meal | See the plans |
| `analysis.chain_growth()` | [`GET /v1/analysis/chain-growth/{country}`](https://foodapi.net/documentation/analysis/chain-growth) | Chains that open and close outlets | See the plans |
| `analysis.cheapest()` | [`GET /v1/analysis/cheapest/{item}/{place}`](https://foodapi.net/documentation/analysis/cheapest) | Where an item costs least around a place | See the plans |
| `analysis.staples_alert()` | [`GET /v1/analysis/staples-alert/{country}`](https://foodapi.net/documentation/analysis/staples-alert) | Staples far above their trend | See the plans |
| `analysis.work_minutes()` | [`GET /v1/analysis/work-minutes/{item}/{country}`](https://foodapi.net/documentation/analysis/work-minutes) | How long one works for an item | See the plans |
| `analysis.regional_gap()` | [`GET /v1/analysis/regional-gap/{country}`](https://foodapi.net/documentation/analysis/regional-gap) | The dearest and cheapest regions | See the plans |
| `analysis.basket_compare()` | [`GET /v1/analysis/basket-compare`](https://foodapi.net/documentation/analysis/basket-compare) | One basket across cities | See the plans |
| `analysis.price_drivers()` | [`GET /v1/analysis/price-drivers/{item}`](https://foodapi.net/documentation/analysis/price-drivers) | What moved a price: world prices, currency, fuel or season | See the plans |

### Countries, regions and cities

| Call | Endpoint | What it gives | Plan |
|---|---|---|---|
| `places.countries()` | [`GET /v1/countries`](https://foodapi.net/documentation/places/countries) | Every country, and how much is held for it | Free |
| `places.country()` | [`GET /v1/countries/{country}`](https://foodapi.net/documentation/places/country) | One country | Free |
| `places.regions()` | [`GET /v1/countries/{country}/regions`](https://foodapi.net/documentation/places/countries-regions) | The regions of a country, priced or not | Free |
| `places.region()` | [`GET /v1/regions/{region}`](https://foodapi.net/documentation/places/region) | One region | Free |
| `places.cities()` | [`GET /v1/cities`](https://foodapi.net/documentation/places/cities) | Cities by country, size or distance | Free |

### Currencies, units and languages

| Call | Endpoint | What it gives | Plan |
|---|---|---|---|
| `reference.currencies()` | [`GET /v1/currencies`](https://foodapi.net/documentation/places/currencies) | Currencies with their newest rate | Free |
| `reference.fx()` | [`GET /v1/fx/{currency}/{month}`](https://foodapi.net/documentation/places/fx-rate) | A currency's rate in a month | Free |
| `reference.units()` | [`GET /v1/units`](https://foodapi.net/documentation/places/units) | Units and pack sizes, and what they convert to | Free |
| `reference.languages()` | [`GET /v1/languages`](https://foodapi.net/documentation/places/languages) | The languages that names come in | Free |

### What is held

| Call | Endpoint | What it gives | Plan |
|---|---|---|---|
| `coverage.list()` | [`GET /v1/coverage`](https://foodapi.net/documentation/places/coverage) | What is held for each country, and since when | Free |
| `coverage.common()` | [`GET /v1/coverage/common`](https://foodapi.net/documentation/places/coverage-common) | The foods priced in every country you name | Free |
| `coverage.status()` | [`GET /v1/status`](https://foodapi.net/documentation/places/status) | How fresh each part of the record is | Free |

`GET /v1/coverage` needs no key: open [api.foodapi.net/v1/coverage](https://api.foodapi.net/v1/coverage) to see what is held before you choose a plan.

### Search

| Call | Endpoint | What it gives | Plan |
|---|---|---|---|
| `search.find()` | [`GET /v1/search`](https://foodapi.net/documentation/places/search) | Foods, products, shops, markets, restaurants and dishes by name, misspelt or not | Free |

### Questions and answers

| Call | Endpoint | What it gives | Plan |
|---|---|---|---|
| `faq.list()` | [`GET /v1/faq`](https://foodapi.net/documentation) | The questions people ask, with their answers | Free |
| `faq.get()` | [`GET /v1/faq/{id}`](https://foodapi.net/documentation) | One question and its answer | Free |

### Your key

| Call | Endpoint | What it gives | Plan |
|---|---|---|---|
| `account.usage()` | [`GET /v1/usage`](https://foodapi.net/documentation/places/usage) | The plan, the calls used and left | Free |
| `account.alerts()` | [`GET /v1/alerts`](https://foodapi.net/documentation/places/alerts) | Your price alerts | Free |

## Paging

Long lists come up to 50 rows a page. `items()` walks all of them, fetching as it goes:

```python
for row in food.prices.latest("GB").items():                 # every price
    ...
for row in food.prices.latest("GB").items(max=100):          # the first 100
    ...
for page in food.chains.list("GB").pages():
    print(len(page), "of", page.meta["count"])
```

Each page is one call.

## Async

`AsyncClient` has the same resources and calls:

```python
import asyncio
from foodapi import AsyncClient

async def main():
    async with AsyncClient() as food:
        a, b = await asyncio.gather(food.foods.get("rice"), food.foods.get("butter"))
        print(a["name"], b["name"])
        page = await food.inflation.list()
        async for row in page.items(max=10):
            print(row["country"]["name"], row["y1"])

asyncio.run(main())
```

## Errors

Every error extends `FoodAPIError`. Those the API sends also carry `status`, `code` and `param`, the parameter at fault when there is one.

| Exception | When |
|---|---|
| `AuthenticationError` | No key, or one the API does not know |
| `UpgradeRequiredError` | The endpoint, the country or the month is not on your plan |
| `NotFoundError` | Nothing has that id or name, or the month is not out yet |
| `ValidationError` | A parameter is missing or malformed; the message names it |
| `RateLimitError` | Too many calls at once, and the retries ran out |
| `QuotaExceededError` | The month's calls are spent |
| `ServerError` | Something went wrong on the API's side |
| `ConnectionError` | No answer came back |

```python
from foodapi import NotFoundError, UpgradeRequiredError

try:
    prices = food.prices.series("no-such-food", "GB")
except NotFoundError:
    print("No such food")
except UpgradeRequiredError as e:
    print(e)
```

The API's own list is on the [errors page](https://foodapi.net/documentation/errors).

## Limits and retries

- Server errors and lost connections are tried twice more, with a growing wait. `not_ready`, for data that is not loaded yet, is not.
- A spent quota, a bad request or a missing plan is raised at once.
- `food.last_rate_limit` holds the calls left from the last answer, and `food.account.usage()` reads them in full without counting as a call.

The limits for each plan are on the [limits page](https://foodapi.net/documentation/limits).

## Settings

```python
Client(
    api_key=None,          # or FOOD_API_KEY
    timeout=90.0,          # seconds for one call
    max_retries=2,
    max_retry_delay=60.0,  # a longer wait is raised instead
    http_client=None,      # your own httpx.Client, for a proxy
)
```

Any path can also be asked for directly: `food.get("/v1/foods/{food}/nutrition", {"food": "rice"})`.

## Questions

**Is there a free food price API?** Yes. A [free key](https://foodapi.net/signup) opens the prices, foods, markets and inflation of five countries for the last three months, at 1,000 calls a month, with no card.

**Are the prices per kilo?** An item is priced as it is sold. `food.prices.food_countries("rice")` gives one food per kilo in every country, and `food.prices.per_kg("BR", group="cereals")` the foods of one country, so that packs of any size compare.

**In which currency?** Local currency and US dollars, side by side. The dollar price is `None` for a month without a usable rate, and so is the dollar total of a basket that holds such a price. Most price calls also take `currency="EUR"` or another code.

**How far back do prices go?** It differs by country and item: some series reach back to 2000. `food.places.countries()` says the first month for each country and kind of price.

**Why do some answers have no rows?** That country, month or kind of price is not held. `food.coverage.list(country="KE")` shows what is.

**Does it have nutrition data?** Yes: energy and nutrients for 100 g of a food, and what household portions weigh.

**Can an AI assistant use it?** Yes. The API has its own MCP server at `https://api.foodapi.net/mcp`, described in the [documentation](https://foodapi.net/documentation).

**Something is wrong or missing.** For the data or your account, use the [support page](https://foodapi.net/support). For this client, open an [issue](https://github.com/Food-API/python-sdk/issues).

## Licence

The code is MIT licensed, see [LICENSE](LICENSE).
