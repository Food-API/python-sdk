"""Every endpoint, grouped as resources. Each is written once and serves both clients: on
:class:`~foodapi.Client` a call returns a :class:`~foodapi.Response`, on
:class:`~foodapi.AsyncClient` an awaitable :class:`~foodapi.AsyncResponse`.

Each description ends with the smallest plan that opens it: https://foodapi.net/pricing

``country`` is two letters, such as ``KE``, and ``region`` a code such as ``KE-30``. A month is ``2026-09``. Foods, items and
places go by their id or by their name in the address, such as ``rice``. ``kind`` is what sort of price it is, such as
``observed``, ``official`` or ``wholesale``. Prices come in local currency and in US dollars. A page holds up to 50 rows.
"""

from __future__ import annotations

from typing import Any, Generic, Mapping, Optional, Sequence, TypeVar, Union

R = TypeVar("R")


class _Resource(Generic[R]):
    def __init__(self, client: Any) -> None:
        self._c = client

    def _get(self, path: str, /, **params: Any) -> R:
        # "from" is a word Python keeps for itself, so the methods say from_month and to_month.
        named = {{"from_month": "from", "to_month": "to"}.get(k, k): v for k, v in params.items()}
        return self._c.get(path, named)  # type: ignore[no-any-return]


class Prices(_Resource[R]):
    """What food costs, by month, in local currency and US dollars."""

    def list(self, country: str, *, item: Optional[str] = None, food: Optional[str] = None,
             group: Optional[str] = None, region: Optional[str] = None, city: Optional[str] = None,
             kind: Optional[str] = None, month: Optional[str] = None, from_month: Optional[str] = None,
             to_month: Optional[str] = None, min_places: Optional[int] = None, currency: Optional[str] = None,
             lang: Optional[str] = None, sort: Optional[str] = None, limit: Optional[int] = None,
             cursor: Optional[str] = None) -> R:
        """``GET /v1/prices``: prices in a country, by item, food, region, kind and month. Plan: Free."""
        return self._get("/v1/prices", country=country, item=item, food=food, group=group, region=region, city=city,
                         kind=kind, month=month, from_month=from_month, to_month=to_month, min_places=min_places,
                         currency=currency, lang=lang, sort=sort, limit=limit, cursor=cursor)

    def latest(self, country: Optional[str] = None, *, region: Optional[str] = None, city: Optional[str] = None,
               item: Optional[str] = None, food: Optional[str] = None, group: Optional[str] = None,
               kind: Optional[str] = None, max_age: Optional[int] = None, min_places: Optional[int] = None,
               currency: Optional[str] = None, lang: Optional[str] = None, sort: Optional[str] = None,
               limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/prices/latest``: the newest price of each item in a country. Plan: Free."""
        return self._get("/v1/prices/latest", country=country, region=region, city=city, item=item, food=food,
                         group=group, kind=kind, max_age=max_age, min_places=min_places, currency=currency, lang=lang,
                         sort=sort, limit=limit, cursor=cursor)

    def series(self, item: str, country: Optional[str] = None, *, region: Optional[str] = None,
               from_month: Optional[str] = None, to_month: Optional[str] = None, kind: Optional[str] = None,
               currency: Optional[str] = None, lang: Optional[str] = None, limit: Optional[int] = None,
               cursor: Optional[str] = None) -> R:
        """``GET /v1/prices/{item}/series``: one item month by month, as far back as it is held. Plan:
        Free."""
        return self._get("/v1/prices/{item}/series", item=item, country=country, region=region, from_month=from_month,
                         to_month=to_month, kind=kind, currency=currency, lang=lang, limit=limit, cursor=cursor)

    def countries(self, item: str, *, month: Optional[str] = None, kind: Optional[str] = None,
                  continent: Optional[str] = None, countries: Optional[Union[str, Sequence[str]]] = None,
                  carry: Optional[int] = None, min_places: Optional[int] = None, currency: Optional[str] = None,
                  lang: Optional[str] = None, sort: Optional[str] = None, limit: Optional[int] = None,
                  cursor: Optional[str] = None) -> R:
        """``GET /v1/prices/{item}/countries``: one item in every country, cheapest first. Plan: Free."""
        return self._get("/v1/prices/{item}/countries", item=item, month=month, kind=kind, continent=continent,
                         countries=countries, carry=carry, min_places=min_places, currency=currency, lang=lang,
                         sort=sort, limit=limit, cursor=cursor)

    def countries_series(self, item: str, countries: Optional[Union[str, Sequence[str]]] = None, *,
                         continent: Optional[str] = None, from_month: Optional[str] = None,
                         to_month: Optional[str] = None, kind: Optional[str] = None, currency: Optional[str] = None,
                         min_places: Optional[int] = None, lang: Optional[str] = None, limit: Optional[int] = None,
                         cursor: Optional[str] = None) -> R:
        """``GET /v1/prices/{item}/countries/series``: one item month by month in several countries. Plan:
        Free."""
        return self._get("/v1/prices/{item}/countries/series", item=item, countries=countries, continent=continent,
                         from_month=from_month, to_month=to_month, kind=kind, currency=currency,
                         min_places=min_places, lang=lang, limit=limit, cursor=cursor)

    def regions(self, item: str, country: str, *, month: Optional[str] = None, kind: Optional[str] = None,
                empty: Optional[bool] = None, min_places: Optional[int] = None, currency: Optional[str] = None,
                lang: Optional[str] = None, sort: Optional[str] = None, limit: Optional[int] = None,
                cursor: Optional[str] = None) -> R:
        """``GET /v1/prices/{item}/regions``: one item in every region of a country. Plan: Free."""
        return self._get("/v1/prices/{item}/regions", item=item, country=country, month=month, kind=kind, empty=empty,
                         min_places=min_places, currency=currency, lang=lang, sort=sort, limit=limit, cursor=cursor)

    def food(self, food: str, country: str, *, region: Optional[str] = None, month: Optional[str] = None,
             kind: Optional[str] = None, form: Optional[str] = None, min_places: Optional[int] = None,
             currency: Optional[str] = None, lang: Optional[str] = None, sort: Optional[str] = None,
             limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/prices/food/{food}``: every form and pack of one food in a country. Plan: Free."""
        return self._get("/v1/prices/food/{food}", food=food, country=country, region=region, month=month, kind=kind,
                         form=form, min_places=min_places, currency=currency, lang=lang, sort=sort, limit=limit,
                         cursor=cursor)

    def food_countries(self, food: str, *, month: Optional[str] = None, kind: Optional[str] = None,
                       form: Optional[str] = None, countries: Optional[Union[str, Sequence[str]]] = None,
                       continent: Optional[str] = None, carry: Optional[int] = None, min_places: Optional[int] = None,
                       currency: Optional[str] = None, lang: Optional[str] = None, sort: Optional[str] = None,
                       limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/prices/food/{food}/countries``: one food per kilo in every country, whatever its packs.
        Plan: Free."""
        return self._get("/v1/prices/food/{food}/countries", food=food, month=month, kind=kind, form=form,
                         countries=countries, continent=continent, carry=carry, min_places=min_places,
                         currency=currency, lang=lang, sort=sort, limit=limit, cursor=cursor)

    def per_kg(self, country: str, *, region: Optional[str] = None, group: Optional[str] = None,
               foods: Optional[Union[str, Sequence[str]]] = None, items: Optional[Union[str, Sequence[str]]] = None,
               unit: Optional[str] = None, per: Optional[str] = None, month: Optional[str] = None,
               kind: Optional[str] = None, by: Optional[str] = None, currency: Optional[str] = None,
               lang: Optional[str] = None, sort: Optional[str] = None, limit: Optional[int] = None,
               cursor: Optional[str] = None) -> R:
        """``GET /v1/prices/per-kg``: foods per kilo or litre, so packs of any size compare. Plan: Free."""
        return self._get("/v1/prices/per-kg", country=country, region=region, group=group, foods=foods, items=items,
                         unit=unit, per=per, month=month, kind=kind, by=by, currency=currency, lang=lang, sort=sort,
                         limit=limit, cursor=cursor)

    def changes(self, country: Optional[str] = None, *, region: Optional[str] = None, group: Optional[str] = None,
                month: Optional[str] = None, over: Optional[str] = None, direction: Optional[str] = None,
                min_change: Optional[float] = None, min_places: Optional[int] = None, kind: Optional[str] = None,
                level: Optional[str] = None, currency: Optional[str] = None, lang: Optional[str] = None,
                limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/prices/changes``: the biggest moves since the month before. Plan: Free."""
        return self._get("/v1/prices/changes", country=country, region=region, group=group, month=month, over=over,
                         direction=direction, min_change=min_change, min_places=min_places, kind=kind, level=level,
                         currency=currency, lang=lang, limit=limit, cursor=cursor)

    def new(self, country: Optional[str] = None, *, region: Optional[str] = None, group: Optional[str] = None,
            month: Optional[str] = None, reason: Optional[str] = None, kind: Optional[str] = None,
            min_places: Optional[int] = None, currency: Optional[str] = None, lang: Optional[str] = None,
            sort: Optional[str] = None, limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/prices/new``: items, places and kinds seen for the first time this month. Plan: Free."""
        return self._get("/v1/prices/new", country=country, region=region, group=group, month=month, reason=reason,
                         kind=kind, min_places=min_places, currency=currency, lang=lang, sort=sort, limit=limit,
                         cursor=cursor)

    def revisions(self, country: Optional[str] = None, *, item: Optional[str] = None, month: Optional[str] = None,
                  kind: Optional[str] = None, revised_from: Optional[str] = None, revised_to: Optional[str] = None,
                  limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/prices/revisions``: published prices that were corrected: before, after and when. Plan:
        Free."""
        return self._get("/v1/prices/revisions", country=country, item=item, month=month, kind=kind,
                         revised_from=revised_from, revised_to=revised_to, limit=limit, cursor=cursor)


class Inflation(_Resource[R]):
    """Food inflation, official or worked out from the prices."""

    def list(self, *, continent: Optional[str] = None, quality: Optional[str] = None, sort: Optional[str] = None,
             limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/inflation``: the newest food inflation of every country. Plan: Free."""
        return self._get("/v1/inflation", continent=continent, quality=quality, sort=sort, limit=limit, cursor=cursor)

    def world(self, *, month: Optional[str] = None) -> R:
        """``GET /v1/inflation/world``: the world and each continent. Plan: Country pass."""
        return self._get("/v1/inflation/world", month=month)

    def get(self, country: str, *, month: Optional[str] = None) -> R:
        """``GET /v1/inflation/{country}``: one country, group by group, beside the official figure. Plan:
        Free."""
        return self._get("/v1/inflation/{country}", country=country, month=month)

    def history(self, country: str, *, from_month: Optional[str] = None, to_month: Optional[str] = None,
                limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/inflation/{country}/history``: one country month by month, with its index. Plan: Free."""
        return self._get("/v1/inflation/{country}/history", country=country, from_month=from_month, to_month=to_month,
                         limit=limit, cursor=cursor)

    def group(self, country: str, group: str, *, from_month: Optional[str] = None, to_month: Optional[str] = None,
              limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/inflation/{country}/groups/{group}``: one food group of a country month by month. Plan:
        Country pass."""
        return self._get("/v1/inflation/{country}/groups/{group}", country=country, group=group,
                         from_month=from_month, to_month=to_month, limit=limit, cursor=cursor)

    def drivers(self, country: str, *, month: Optional[str] = None) -> R:
        """``GET /v1/inflation/{country}/drivers``: the foods that push a country up or down. Plan: Country
        pass."""
        return self._get("/v1/inflation/{country}/drivers", country=country, month=month)

    def compare(self, country: str, *, from_month: Optional[str] = None, to_month: Optional[str] = None,
                limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/inflation/{country}/compare``: the measured figure beside the official one, month by
        month. Plan: Country pass."""
        return self._get("/v1/inflation/{country}/compare", country=country, from_month=from_month, to_month=to_month,
                         limit=limit, cursor=cursor)

    def food_and_fuel(self, country: str, *, from_month: Optional[str] = None, to_month: Optional[str] = None,
                      limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/inflation/{country}/food-and-fuel``: food and fuel prices together. Plan: Free."""
        return self._get("/v1/inflation/{country}/food-and-fuel", country=country, from_month=from_month,
                         to_month=to_month, limit=limit, cursor=cursor)

    def regions(self, country: str, *, month: Optional[str] = None, region: Optional[str] = None,
                from_month: Optional[str] = None, to_month: Optional[str] = None, sort: Optional[str] = None,
                limit: Optional[int] = None) -> R:
        """``GET /v1/inflation/{country}/regions``: each region of a country. Plan: Country pass."""
        return self._get("/v1/inflation/{country}/regions", country=country, month=month, region=region,
                         from_month=from_month, to_month=to_month, sort=sort, limit=limit)


class Foods(_Resource[R]):
    """Foods: what they are, what is in them."""

    def list(self, q: Optional[str] = None, *, group: Optional[str] = None, country: Optional[str] = None,
             kind: Optional[str] = None, lang: Optional[str] = None, sort: Optional[str] = None,
             limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/foods``: foods by name in any language, group or country. Plan: Free."""
        return self._get("/v1/foods", q=q, group=group, country=country, kind=kind, lang=lang, sort=sort, limit=limit,
                         cursor=cursor)

    def get(self, food: str, *, lang: Optional[str] = None,
            countries: Optional[Union[str, Sequence[str]]] = None) -> R:
        """``GET /v1/foods/{food}``: one food: its names, forms and where it is priced. Plan: Free."""
        return self._get("/v1/foods/{food}", food=food, lang=lang, countries=countries)

    def nutrition(self, food: str, *, form: Optional[str] = None, state: Optional[str] = None,
                  set: Optional[str] = None, per: Optional[str] = None, lang: Optional[str] = None) -> R:
        """``GET /v1/foods/{food}/nutrition``: what is in 100 g of a food. Plan: Free."""
        return self._get("/v1/foods/{food}/nutrition", food=food, form=form, state=state, set=set, per=per, lang=lang)

    def portions(self, food: str, *, form: Optional[str] = None, state: Optional[str] = None,
                 system: Optional[str] = None, lang: Optional[str] = None) -> R:
        """``GET /v1/foods/{food}/portions``: what a cup, a spoon or a slice weighs. Plan: Free."""
        return self._get("/v1/foods/{food}/portions", food=food, form=form, state=state, system=system, lang=lang)

    def groups(self, *, parent: Optional[str] = None, country: Optional[str] = None, flat: Optional[bool] = None,
               lang: Optional[str] = None) -> R:
        """``GET /v1/groups``: the food groups and their subgroups. Plan: Free."""
        return self._get("/v1/groups", parent=parent, country=country, flat=flat, lang=lang)

    def allergens(self, *, allergen: Optional[str] = None, group: Optional[str] = None, lang: Optional[str] = None,
                  limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/allergens``: the allergens, and the foods that carry one. Plan: Free."""
        return self._get("/v1/allergens", allergen=allergen, group=group, lang=lang, limit=limit, cursor=cursor)


class Ingredients(_Resource[R]):
    """Ingredients for cooking."""

    def list(self, q: Optional[str] = None, *, cuisine: Optional[str] = None, allergen: Optional[str] = None,
             diet: Optional[str] = None, country: Optional[str] = None, lang: Optional[str] = None,
             limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/ingredients``: ingredients by name, cuisine, allergen or diet. Plan: Free."""
        return self._get("/v1/ingredients", q=q, cuisine=cuisine, allergen=allergen, diet=diet, country=country,
                         lang=lang, limit=limit, cursor=cursor)

    def get(self, ingredient: str, *, country: Optional[str] = None, lang: Optional[str] = None) -> R:  # noqa: A002
        """``GET /v1/ingredients/{id}``: one ingredient: allergens, uses and the foods it can be. Plan:
        Free."""
        return self._get("/v1/ingredients/{id}", id=ingredient, country=country, lang=lang)

    def substitutes(self, ingredient: str, *, place: Optional[str] = None, use: Optional[str] = None,  # noqa: A002
                    diet: Optional[str] = None, allergen: Optional[str] = None, month: Optional[str] = None,
                    lang: Optional[str] = None) -> R:
        """``GET /v1/ingredients/{id}/substitutes``: what to use instead, how much of it, and what it costs.
        Plan: Kitchen."""
        return self._get("/v1/ingredients/{id}/substitutes", id=ingredient, place=place, use=use, diet=diet,
                         allergen=allergen, month=month, lang=lang)

    def seasons(self, ingredient: str, country: str, *, region: Optional[str] = None, kind: Optional[str] = None,
                years: Optional[int] = None, lang: Optional[str] = None) -> R:
        """``GET /v1/ingredients/{id}/seasons``: the months in which it is cheapest. Plan: Free."""
        return self._get("/v1/ingredients/{id}/seasons", id=ingredient, country=country, region=region, kind=kind,
                         years=years, lang=lang)


class Items(_Resource[R]):
    """Products as they are sold, and their brands."""

    def list(self, q: Optional[str] = None, *, food: Optional[str] = None, group: Optional[str] = None,
             brand: Optional[str] = None, barcode: Optional[str] = None, country: Optional[str] = None,
             size_min: Optional[float] = None, size_max: Optional[float] = None, lang: Optional[str] = None,
             sort: Optional[str] = None, limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/items``: products by name, brand, barcode or pack. Plan: Free."""
        return self._get("/v1/items", q=q, food=food, group=group, brand=brand, barcode=barcode, country=country,
                         size_min=size_min, size_max=size_max, lang=lang, sort=sort, limit=limit, cursor=cursor)

    def get(self, item: str, *, countries: Optional[Union[str, Sequence[str]]] = None,
            lang: Optional[str] = None) -> R:
        """``GET /v1/items/{item}``: one product: its pack, its barcode and where it is priced. Plan: Free."""
        return self._get("/v1/items/{item}", item=item, countries=countries, lang=lang)

    def grocers(self, item: str, country: str, *, month: Optional[str] = None, on_promotion: Optional[bool] = None,
                currency: Optional[str] = None, lang: Optional[str] = None, sort: Optional[str] = None,
                limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/items/{item}/grocers``: one product's price at each grocer. Plan: Free."""
        return self._get("/v1/items/{item}/grocers", item=item, country=country, month=month,
                         on_promotion=on_promotion, currency=currency, lang=lang, sort=sort, limit=limit,
                         cursor=cursor)

    def brands(self, q: Optional[str] = None, *, country: Optional[str] = None, group: Optional[str] = None,
               food: Optional[str] = None, min_items: Optional[int] = None, lang: Optional[str] = None,
               sort: Optional[str] = None, limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/brands``: brands on the shelves. Plan: Free."""
        return self._get("/v1/brands", q=q, country=country, group=group, food=food, min_items=min_items, lang=lang,
                         sort=sort, limit=limit, cursor=cursor)

    def brand(self, brand: str, *, country: Optional[str] = None, month: Optional[str] = None,
              products: Optional[int] = None, lang: Optional[str] = None) -> R:
        """``GET /v1/brands/{brand}``: one brand, country by country. Plan: Free."""
        return self._get("/v1/brands/{brand}", brand=brand, country=country, month=month, products=products,
                         lang=lang)


class Markets(_Resource[R]):
    """Produce and grain markets."""

    def list(self, country: Optional[str] = None, *, region: Optional[str] = None, type: Optional[str] = None,
             food: Optional[str] = None, near: Optional[str] = None, within: Optional[float] = None,
             active: Optional[bool] = None, lang: Optional[str] = None, limit: Optional[int] = None,
             cursor: Optional[str] = None) -> R:
        """``GET /v1/markets``: markets by country, region or food, or near a point. Plan: Free."""
        return self._get("/v1/markets", country=country, region=region, type=type, food=food, near=near,
                         within=within, active=active, lang=lang, limit=limit, cursor=cursor)

    def get(self, market: str, *, group: Optional[str] = None, currency: Optional[str] = None,
            lang: Optional[str] = None) -> R:
        """``GET /v1/markets/{market}``: one market and the newest price of each item. Plan: Free."""
        return self._get("/v1/markets/{market}", market=market, group=group, currency=currency, lang=lang)

    def prices(self, market: str, item: Optional[str] = None, *, every: Optional[str] = None,
               from_month: Optional[str] = None, to_month: Optional[str] = None, currency: Optional[str] = None,
               lang: Optional[str] = None, limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/markets/{market}/prices``: a market's prices week by week. Plan: Free."""
        return self._get("/v1/markets/{market}/prices", market=market, item=item, every=every, from_month=from_month,
                         to_month=to_month, currency=currency, lang=lang, limit=limit, cursor=cursor)


class Wholesale(_Resource[R]):
    """Trade prices."""

    def prices(self, country: str, *, item: Optional[str] = None, food: Optional[str] = None,
               region: Optional[str] = None, month: Optional[str] = None, currency: Optional[str] = None,
               lang: Optional[str] = None, sort: Optional[str] = None, limit: Optional[int] = None,
               cursor: Optional[str] = None) -> R:
        """``GET /v1/wholesale``: wholesale prices of an item across the markets of a country. Plan: Free."""
        return self._get("/v1/wholesale", country=country, item=item, food=food, region=region, month=month,
                         currency=currency, lang=lang, sort=sort, limit=limit, cursor=cursor)

    def list(self, country: Optional[str] = None, *, region: Optional[str] = None, group: Optional[str] = None,
             delivers: Optional[bool] = None, lang: Optional[str] = None, sort: Optional[str] = None,
             limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/wholesalers``: cash and carry chains. Plan: Free."""
        return self._get("/v1/wholesalers", country=country, region=region, group=group, delivers=delivers, lang=lang,
                         sort=sort, limit=limit, cursor=cursor)

    def get(self, wholesaler: str, country: str, *, region: Optional[str] = None, month: Optional[str] = None,
            group: Optional[str] = None, food: Optional[str] = None, currency: Optional[str] = None,
            lang: Optional[str] = None, sort: Optional[str] = None, limit: Optional[int] = None,
            cursor: Optional[str] = None) -> R:
        """``GET /v1/wholesalers/{id}``: one wholesaler's prices, beside the shelf price. Plan: Free."""
        return self._get("/v1/wholesalers/{id}", id=wholesaler, country=country, region=region, month=month,
                         group=group, food=food, currency=currency, lang=lang, sort=sort, limit=limit, cursor=cursor)


class Grocers(_Resource[R]):
    """Supermarkets and online grocers."""

    def list(self, country: Optional[str] = None, *, type: Optional[str] = None, group: Optional[str] = None,
             min_items: Optional[int] = None, lang: Optional[str] = None, sort: Optional[str] = None,
             limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/grocers``: the grocers of a country. Plan: Free."""
        return self._get("/v1/grocers", country=country, type=type, group=group, min_items=min_items, lang=lang,
                         sort=sort, limit=limit, cursor=cursor)

    def get(self, grocer: str, *, country: Optional[str] = None, month: Optional[str] = None,
            regions: Optional[bool] = None, lang: Optional[str] = None) -> R:
        """``GET /v1/grocers/{grocer}``: one grocer: its stores and range in each country. Plan: Free."""
        return self._get("/v1/grocers/{grocer}", grocer=grocer, country=country, month=month, regions=regions,
                         lang=lang)

    def products(self, grocer: str, country: str, *, month: Optional[str] = None, group: Optional[str] = None,
                 food: Optional[str] = None, brand: Optional[str] = None, on_promotion: Optional[bool] = None,
                 currency: Optional[str] = None, lang: Optional[str] = None, sort: Optional[str] = None,
                 limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/grocers/{grocer}/products``: a grocer's products, with the regular and the promotion
        price. Plan: Data desk."""
        return self._get("/v1/grocers/{grocer}/products", grocer=grocer, country=country, month=month, group=group,
                         food=food, brand=brand, on_promotion=on_promotion, currency=currency, lang=lang, sort=sort,
                         limit=limit, cursor=cursor)

    def promotions(self, country: str, *, grocer: Optional[str] = None, group: Optional[str] = None,  # noqa: A002
                   food: Optional[str] = None, brand: Optional[str] = None, type: Optional[str] = None,
                   min_cut: Optional[float] = None, month: Optional[str] = None, currency: Optional[str] = None,
                   lang: Optional[str] = None, sort: Optional[str] = None, limit: Optional[int] = None,
                   cursor: Optional[str] = None) -> R:
        """``GET /v1/promotions``: what is on promotion, and how deep the cut is. Plan: Data desk."""
        return self._get("/v1/promotions", country=country, grocer=grocer, group=group, food=food, brand=brand,
                         type=type, min_cut=min_cut, month=month, currency=currency, lang=lang, sort=sort,
                         limit=limit, cursor=cursor)


class Chains(_Resource[R]):
    """Shops and restaurants that belong to a chain."""

    def list(self, country: Optional[str] = None, *, region: Optional[str] = None, type: Optional[str] = None,
             q: Optional[str] = None, min_outlets: Optional[int] = None, month: Optional[str] = None,
             lang: Optional[str] = None, sort: Optional[str] = None, limit: Optional[int] = None,
             cursor: Optional[str] = None) -> R:
        """``GET /v1/chains``: chains and how many outlets they have. Plan: Free."""
        return self._get("/v1/chains", country=country, region=region, type=type, q=q, min_outlets=min_outlets,
                         month=month, lang=lang, sort=sort, limit=limit, cursor=cursor)

    def get(self, chain: str, *, country: Optional[str] = None, month: Optional[str] = None,
            empty: Optional[bool] = None, lang: Optional[str] = None) -> R:
        """``GET /v1/chains/{chain}``: one chain, with its outlets by region. Plan: Free."""
        return self._get("/v1/chains/{chain}", chain=chain, country=country, month=month, empty=empty, lang=lang)

    def history(self, chain: str, *, country: Optional[str] = None, region: Optional[str] = None,
                from_month: Optional[str] = None, to_month: Optional[str] = None, lang: Optional[str] = None,
                limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/chains/{chain}/history``: a chain's outlets month by month. Plan: Free."""
        return self._get("/v1/chains/{chain}/history", chain=chain, country=country, region=region,
                         from_month=from_month, to_month=to_month, lang=lang, limit=limit, cursor=cursor)

    def outlets(self, country: str, *, region: Optional[str] = None, type: Optional[str] = None,  # noqa: A002
                month: Optional[str] = None, from_month: Optional[str] = None, to_month: Optional[str] = None,
                chains: Optional[str] = None, lang: Optional[str] = None, limit: Optional[int] = None,
                cursor: Optional[str] = None) -> R:
        """``GET /v1/outlets``: food outlets by region and type. Plan: Free."""
        return self._get("/v1/outlets", country=country, region=region, type=type, month=month, from_month=from_month,
                         to_month=to_month, chains=chains, lang=lang, limit=limit, cursor=cursor)


class Restaurants(_Resource[R]):
    """Restaurants and their menus."""

    def list(self, country: str, city: Optional[str] = None, *, region: Optional[str] = None,  # noqa: A002
             cuisine: Optional[str] = None, type: Optional[str] = None, chain: Optional[str] = None,
             level: Optional[str] = None, menu: Optional[bool] = None, near: Optional[str] = None,
             within: Optional[float] = None, lang: Optional[str] = None, limit: Optional[int] = None,
             cursor: Optional[str] = None) -> R:
        """``GET /v1/restaurants``: restaurants by city, cuisine, type or price level. Plan: Free."""
        return self._get("/v1/restaurants", country=country, city=city, region=region, cuisine=cuisine, type=type,
                         chain=chain, level=level, menu=menu, near=near, within=within, lang=lang, limit=limit,
                         cursor=cursor)

    def get(self, restaurant: str, *, month: Optional[str] = None, lang: Optional[str] = None) -> R:  # noqa: A002
        """``GET /v1/restaurants/{id}``: one restaurant. Plan: Free."""
        return self._get("/v1/restaurants/{id}", id=restaurant, month=month, lang=lang)

    def menu(self, restaurant: str, *, month: Optional[str] = None, section: Optional[str] = None,  # noqa: A002
             channel: Optional[str] = None, currency: Optional[str] = None, lang: Optional[str] = None) -> R:
        """``GET /v1/restaurants/{id}/menu``: a restaurant's menu with prices. Plan: Free."""
        return self._get("/v1/restaurants/{id}/menu", id=restaurant, month=month, section=section, channel=channel,
                         currency=currency, lang=lang)

    def cuisines(self, country: Optional[str] = None, *, city: Optional[str] = None, region: Optional[str] = None,
                 parent: Optional[str] = None, month: Optional[str] = None, lang: Optional[str] = None,
                 sort: Optional[str] = None, limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/cuisines``: the cuisines of a country or city, and how many places serve them. Plan:
        Free."""
        return self._get("/v1/cuisines", country=country, city=city, region=region, parent=parent, month=month,
                         lang=lang, sort=sort, limit=limit, cursor=cursor)


class Dishes(_Resource[R]):
    """Dishes and what they cost to eat out."""

    def list(self, q: Optional[str] = None, *, cuisine: Optional[str] = None, course: Optional[str] = None,
             country: Optional[str] = None, city: Optional[str] = None, diet: Optional[str] = None,
             lang: Optional[str] = None, sort: Optional[str] = None, limit: Optional[int] = None,
             cursor: Optional[str] = None) -> R:
        """``GET /v1/dishes``: dishes by name, cuisine or course. Plan: Free."""
        return self._get("/v1/dishes", q=q, cuisine=cuisine, course=course, country=country, city=city, diet=diet,
                         lang=lang, sort=sort, limit=limit, cursor=cursor)

    def get(self, dish: str, *, country: Optional[str] = None, lang: Optional[str] = None) -> R:
        """``GET /v1/dishes/{dish}``: one dish and what goes into it. Plan: Free."""
        return self._get("/v1/dishes/{dish}", dish=dish, country=country, lang=lang)

    def prices(self, dish: str, country: Optional[str] = None, *, city: Optional[str] = None,
               month: Optional[str] = None, channel: Optional[str] = None, min_menus: Optional[int] = None,
               currency: Optional[str] = None, lang: Optional[str] = None, sort: Optional[str] = None,
               limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/dishes/{dish}/prices``: what a dish costs on the menu, city by city. Plan: Free."""
        return self._get("/v1/dishes/{dish}/prices", dish=dish, country=country, city=city, month=month,
                         channel=channel, min_menus=min_menus, currency=currency, lang=lang, sort=sort, limit=limit,
                         cursor=cursor)


class Delivery(_Resource[R]):
    """Delivery platforms."""

    def list(self, country: Optional[str] = None, *, city: Optional[str] = None, type: Optional[str] = None,
             month: Optional[str] = None, lang: Optional[str] = None, sort: Optional[str] = None,
             limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/delivery``: the platforms of a country. Plan: Free."""
        return self._get("/v1/delivery", country=country, city=city, type=type, month=month, lang=lang, sort=sort,
                         limit=limit, cursor=cursor)

    def coverage(self, platform: str, country: str, *, region: Optional[str] = None, month: Optional[str] = None,
                 left: Optional[bool] = None, lang: Optional[str] = None, sort: Optional[str] = None,
                 limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/delivery/{platform}/coverage``: the cities a platform serves. Plan: Free."""
        return self._get("/v1/delivery/{platform}/coverage", platform=platform, country=country, region=region,
                         month=month, left=left, lang=lang, sort=sort, limit=limit, cursor=cursor)

    def fees(self, platform: str, country: str, *, city: Optional[str] = None, month: Optional[str] = None,
             order: Optional[float] = None, km: Optional[float] = None, currency: Optional[str] = None,
             lang: Optional[str] = None, limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/delivery/{platform}/fees``: what a platform charges for delivery and service. Plan:
        Free."""
        return self._get("/v1/delivery/{platform}/fees", platform=platform, country=country, city=city, month=month,
                         order=order, km=km, currency=currency, lang=lang, limit=limit, cursor=cursor)


class Recipes(_Resource[R]):
    """Recipes and what they cost to cook."""

    def list(self, q: Optional[str] = None, *, cuisine: Optional[str] = None, diet: Optional[str] = None,
             allergen: Optional[str] = None, ingredient: Optional[str] = None, max_minutes: Optional[int] = None,
             priced_in: Optional[str] = None, lang: Optional[str] = None, limit: Optional[int] = None,
             cursor: Optional[str] = None) -> R:
        """``GET /v1/recipes``: recipes by dish, cuisine, diet or ingredient. Plan: Kitchen."""
        return self._get("/v1/recipes", q=q, cuisine=cuisine, diet=diet, allergen=allergen, ingredient=ingredient,
                         max_minutes=max_minutes, priced_in=priced_in, lang=lang, limit=limit, cursor=cursor)

    def get(self, recipe: str, *, servings: Optional[int] = None, lang: Optional[str] = None) -> R:  # noqa: A002
        """``GET /v1/recipes/{id}``: one recipe: ingredients and steps. Plan: Kitchen."""
        return self._get("/v1/recipes/{id}", id=recipe, servings=servings, lang=lang)

    def cost(self, recipe: str, place: str, *, servings: Optional[int] = None, estimate: Optional[bool] = None,
             lang: Optional[str] = None) -> R:
        """``GET /v1/recipes/{id}/cost/{place}``: what a recipe costs to cook in a place. Plan: Kitchen."""
        return self._get("/v1/recipes/{id}/cost/{place}", id=recipe, place=place, servings=servings,
                         estimate=estimate, lang=lang)

    def nutrition(self, recipe: str, *, by_ingredient: Optional[bool] = None, lang: Optional[str] = None) -> R:
        """``GET /v1/recipes/{id}/nutrition``: what is in a serving. Plan: Kitchen."""
        return self._get("/v1/recipes/{id}/nutrition", id=recipe, by_ingredient=by_ingredient, lang=lang)

    def from_ingredients(self, have: Union[str, Sequence[str]], *, missing_max: Optional[int] = None,
                         staples: Optional[bool] = None, place: Optional[str] = None, cuisine: Optional[str] = None,
                         diet: Optional[str] = None, lang: Optional[str] = None, sort: Optional[str] = None,
                         limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/recipes/from-ingredients``: what can be cooked from what you have. Plan: Kitchen."""
        return self._get("/v1/recipes/from-ingredients", have=have, missing_max=missing_max, staples=staples,
                         place=place, cuisine=cuisine, diet=diet, lang=lang, sort=sort, limit=limit, cursor=cursor)


class Baskets(_Resource[R]):
    """Baskets of food, priced as one."""

    def list(self, *, mine: Optional[bool] = None, country: Optional[str] = None, lang: Optional[str] = None,
             limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/baskets``: the baskets, such as staples, and your own. Plan: Free."""
        return self._get("/v1/baskets", mine=mine, country=country, lang=lang, limit=limit, cursor=cursor)

    def get(self, basket: str, countries: Union[str, Sequence[str]], *, month: Optional[str] = None,  # noqa: A002
            foods: Optional[Union[str, Sequence[str]]] = None, currency: Optional[str] = None,
            lang: Optional[str] = None) -> R:
        """``GET /v1/baskets/{id}``: one basket in each country you name. Plan: Free."""
        return self._get("/v1/baskets/{id}", id=basket, countries=countries, month=month, foods=foods,
                         currency=currency, lang=lang)

    def cost(self, basket: str, place: str, *, month: Optional[str] = None, from_month: Optional[str] = None,
             to_month: Optional[str] = None, kind: Optional[str] = None, currency: Optional[str] = None,
             lang: Optional[str] = None) -> R:
        """``GET /v1/baskets/{id}/cost/{place}``: one basket in a place, line by line. Plan: Free."""
        return self._get("/v1/baskets/{id}/cost/{place}", id=basket, place=place, month=month, from_month=from_month,
                         to_month=to_month, kind=kind, currency=currency, lang=lang)


class Analysis(_Resource[R]):
    """Questions asked of the prices."""

    def forecast(self, item: str, country: str, *, region: Optional[str] = None, kind: Optional[str] = None,
                 range: Optional[int] = None, currency: Optional[str] = None, lang: Optional[str] = None) -> R:
        """``GET /v1/analysis/forecast/{item}``: a price in the next months, with its range. Plan: See the
        plans."""
        return self._get("/v1/analysis/forecast/{item}", item=item, country=country, region=region, kind=kind,
                         range=range, currency=currency, lang=lang)

    def affordability(self, country: str, *, region: Optional[str] = None, basket: Optional[str] = None,
                      month: Optional[str] = None, from_month: Optional[str] = None, to_month: Optional[str] = None,
                      lang: Optional[str] = None) -> R:
        """``GET /v1/analysis/affordability/{country}``: what a basket takes of a wage. Plan: See the
        plans."""
        return self._get("/v1/analysis/affordability/{country}", country=country, region=region, basket=basket,
                         month=month, from_month=from_month, to_month=to_month, lang=lang)

    def markup(self, item: str, country: str, *, regions: Optional[bool] = None, month: Optional[str] = None,
               from_month: Optional[str] = None, to_month: Optional[str] = None, currency: Optional[str] = None,
               lang: Optional[str] = None) -> R:
        """``GET /v1/analysis/markup/{item}``: from the wholesale price to the shelf. Plan: See the plans."""
        return self._get("/v1/analysis/markup/{item}", item=item, country=country, regions=regions, month=month,
                         from_month=from_month, to_month=to_month, currency=currency, lang=lang)

    def shrinkflation(self, country: str, *, group: Optional[str] = None, brand: Optional[str] = None,
                      grocer: Optional[str] = None, from_month: Optional[str] = None, to_month: Optional[str] = None,
                      min_rise: Optional[float] = None, lang: Optional[str] = None, sort: Optional[str] = None,
                      limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/analysis/shrinkflation``: packs that got smaller at the same price. Plan: See the
        plans."""
        return self._get("/v1/analysis/shrinkflation", country=country, group=group, brand=brand, grocer=grocer,
                         from_month=from_month, to_month=to_month, min_rise=min_rise, lang=lang, sort=sort,
                         limit=limit, cursor=cursor)

    def menu_margin(self, dish: str, place: str, *, price: Optional[float] = None, recipe: Optional[str] = None,
                    kind: Optional[str] = None, channel: Optional[str] = None, month: Optional[str] = None,
                    currency: Optional[str] = None, lang: Optional[str] = None) -> R:
        """``GET /v1/analysis/menu-margin/{dish}/{place}``: what a dish earns at its menu price. Plan: See the
        plans."""
        return self._get("/v1/analysis/menu-margin/{dish}/{place}", dish=dish, place=place, price=price,
                         recipe=recipe, kind=kind, channel=channel, month=month, currency=currency, lang=lang)

    def site_score(self, city: str, *, cuisine: Optional[str] = None, type: Optional[str] = None,  # noqa: A002
                   level: Optional[int] = None, compare: Optional[int] = None, weights: Optional[str] = None,
                   month: Optional[str] = None, lang: Optional[str] = None) -> R:
        """``GET /v1/analysis/site-score/{city}``: how good a city is for a new kitchen. Plan: See the
        plans."""
        return self._get("/v1/analysis/site-score/{city}", city=city, cuisine=cuisine, type=type, level=level,
                         compare=compare, weights=weights, month=month, lang=lang)

    def nutrition_cost(self, place: str, *, measure: Optional[str] = None, group: Optional[str] = None,
                       month: Optional[str] = None, kind: Optional[str] = None, currency: Optional[str] = None,
                       lang: Optional[str] = None, limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/analysis/nutrition-cost/{place}``: what 1,000 kcal cost, food by food. Plan: See the
        plans."""
        return self._get("/v1/analysis/nutrition-cost/{place}", place=place, measure=measure, group=group,
                         month=month, kind=kind, currency=currency, lang=lang, limit=limit, cursor=cursor)

    def confidence(self, country: str, *, kind: Optional[str] = None, month: Optional[str] = None,
                   lang: Optional[str] = None) -> R:
        """``GET /v1/analysis/confidence/{country}``: how far a country's figures can be trusted. Plan: See
        the plans."""
        return self._get("/v1/analysis/confidence/{country}", country=country, kind=kind, month=month, lang=lang)

    def dish_cost(self, dish: str, place: str, *, compare: Optional[str] = None, kind: Optional[str] = None,
                  month: Optional[str] = None, currency: Optional[str] = None, lang: Optional[str] = None) -> R:
        """``GET /v1/analysis/dish-cost/{dish}/{place}``: what the ingredients of a dish cost in a city. Plan:
        See the plans."""
        return self._get("/v1/analysis/dish-cost/{dish}/{place}", dish=dish, place=place, compare=compare, kind=kind,
                         month=month, currency=currency, lang=lang)

    def movers(self, country: Optional[str] = None, *, region: Optional[str] = None, group: Optional[str] = None,
               month: Optional[str] = None, rank: Optional[str] = None, kind: Optional[str] = None,
               top: Optional[int] = None, lang: Optional[str] = None) -> R:
        """``GET /v1/analysis/movers``: the foods that rose and fell most this month. Plan: See the plans."""
        return self._get("/v1/analysis/movers", country=country, region=region, group=group, month=month, rank=rank,
                         kind=kind, top=top, lang=lang)

    def anomalies(self, country: Optional[str] = None, *, region: Optional[str] = None, group: Optional[str] = None,
                  month: Optional[str] = None, side: Optional[str] = None, min_months: Optional[int] = None,
                  kind: Optional[str] = None, lang: Optional[str] = None, limit: Optional[int] = None,
                  cursor: Optional[str] = None) -> R:
        """``GET /v1/analysis/anomalies``: prices outside their usual range. Plan: See the plans."""
        return self._get("/v1/analysis/anomalies", country=country, region=region, group=group, month=month,
                         side=side, min_months=min_months, kind=kind, lang=lang, limit=limit, cursor=cursor)

    def brand_premium(self, brand: str, country: str, *, grocer: Optional[str] = None, month: Optional[str] = None,
                      from_month: Optional[str] = None, to_month: Optional[str] = None,
                      lang: Optional[str] = None) -> R:
        """``GET /v1/analysis/brand-premium/{brand}``: what a brand costs beside own label. Plan: See the
        plans."""
        return self._get("/v1/analysis/brand-premium/{brand}", brand=brand, country=country, grocer=grocer,
                         month=month, from_month=from_month, to_month=to_month, lang=lang)

    def promo_depth(self, grocer: str, country: str, *, month: Optional[str] = None, from_month: Optional[str] = None,
                    to_month: Optional[str] = None, lang: Optional[str] = None) -> R:
        """``GET /v1/analysis/promo-depth/{grocer}``: how often and how deep a grocer cuts. Plan: See the
        plans."""
        return self._get("/v1/analysis/promo-depth/{grocer}", grocer=grocer, country=country, month=month,
                         from_month=from_month, to_month=to_month, lang=lang)

    def fx_pass_through(self, country: str, *, group: Optional[str] = None, against: Optional[str] = None,
                        years: Optional[int] = None, kind: Optional[str] = None, lang: Optional[str] = None) -> R:
        """``GET /v1/analysis/fx-pass-through/{country}``: how much of a currency's move reaches the shelf.
        Plan: See the plans."""
        return self._get("/v1/analysis/fx-pass-through/{country}", country=country, group=group, against=against,
                         years=years, kind=kind, lang=lang)

    def market_size(self, city: str, *, month: Optional[str] = None, chains: Optional[int] = None,
                    currency: Optional[str] = None, lang: Optional[str] = None) -> R:
        """``GET /v1/analysis/market-size/{city}``: outlets, chains and spending in a city. Plan: See the
        plans."""
        return self._get("/v1/analysis/market-size/{city}", city=city, month=month, chains=chains, currency=currency,
                         lang=lang)

    def compare(self, item: str, countries: Union[str, Sequence[str]], *, month: Optional[str] = None,
                kind: Optional[Union[str, Sequence[str]]] = None, lang: Optional[str] = None) -> R:
        """``GET /v1/analysis/compare/{item}``: one item across countries, in dollars. Without a month, each
        country's own newest price. Plan: See the plans."""
        return self._get("/v1/analysis/compare/{item}", item=item, countries=countries, month=month, kind=kind,
                         lang=lang)

    def seasonality(self, item: str, country: str, *, region: Optional[str] = None, kind: Optional[str] = None,
                    years: Optional[int] = None, lang: Optional[str] = None) -> R:
        """``GET /v1/analysis/seasonality/{item}``: the usual year of a price. Plan: See the plans."""
        return self._get("/v1/analysis/seasonality/{item}", item=item, country=country, region=region, kind=kind,
                         years=years, lang=lang)

    def volatility(self, item: str, country: str, *, region: Optional[str] = None, kind: Optional[str] = None,
                   years: Optional[int] = None, lang: Optional[str] = None) -> R:
        """``GET /v1/analysis/volatility/{item}``: how much a price swings. Plan: See the plans."""
        return self._get("/v1/analysis/volatility/{item}", item=item, country=country, region=region, kind=kind,
                         years=years, lang=lang)

    def delivery_premium(self, place: str, *, platform: Optional[str] = None, cuisine: Optional[str] = None,
                         order: Optional[float] = None, km: Optional[float] = None, month: Optional[str] = None,
                         currency: Optional[str] = None, lang: Optional[str] = None) -> R:
        """``GET /v1/analysis/delivery-premium/{place}``: what delivery adds to a meal. Plan: See the
        plans."""
        return self._get("/v1/analysis/delivery-premium/{place}", place=place, platform=platform, cuisine=cuisine,
                         order=order, km=km, month=month, currency=currency, lang=lang)

    def chain_growth(self, country: str, *, region: Optional[str] = None, type: Optional[str] = None,  # noqa: A002
                     months: Optional[int] = None, min_outlets: Optional[int] = None, month: Optional[str] = None,
                     sort: Optional[str] = None, lang: Optional[str] = None, limit: Optional[int] = None,
                     cursor: Optional[str] = None) -> R:
        """``GET /v1/analysis/chain-growth/{country}``: chains that open and close outlets. Plan: See the
        plans."""
        return self._get("/v1/analysis/chain-growth/{country}", country=country, region=region, type=type,
                         months=months, min_outlets=min_outlets, month=month, sort=sort, lang=lang, limit=limit,
                         cursor=cursor)

    def cheapest(self, item: str, place: str, *, seller: Optional[str] = None, max_pack: Optional[float] = None,
                 promotions: Optional[bool] = None, nearby: Optional[bool] = None, month: Optional[str] = None,
                 lang: Optional[str] = None, limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/analysis/cheapest/{item}/{place}``: where an item costs least around a place. Plan: See
        the plans."""
        return self._get("/v1/analysis/cheapest/{item}/{place}", item=item, place=place, seller=seller,
                         max_pack=max_pack, promotions=promotions, nearby=nearby, month=month, lang=lang, limit=limit,
                         cursor=cursor)

    def staples_alert(self, country: str, *, staple: Optional[str] = None, by: Optional[str] = None,
                      min_level: Optional[str] = None, kind: Optional[str] = None, month: Optional[str] = None,
                      lang: Optional[str] = None) -> R:
        """``GET /v1/analysis/staples-alert/{country}``: staples far above their trend. Plan: See the
        plans."""
        return self._get("/v1/analysis/staples-alert/{country}", country=country, staple=staple, by=by,
                         min_level=min_level, kind=kind, month=month, lang=lang)

    def work_minutes(self, item: str, country: str, *, region: Optional[str] = None, compare: Optional[str] = None,
                     month: Optional[str] = None, lang: Optional[str] = None) -> R:
        """``GET /v1/analysis/work-minutes/{item}/{country}``: how long one works for an item. Plan: See the
        plans."""
        return self._get("/v1/analysis/work-minutes/{item}/{country}", item=item, country=country, region=region,
                         compare=compare, month=month, lang=lang)

    def regional_gap(self, country: str, *, basket: Optional[str] = None, group: Optional[str] = None,
                     month: Optional[str] = None, min_priced: Optional[float] = None, currency: Optional[str] = None,
                     lang: Optional[str] = None) -> R:
        """``GET /v1/analysis/regional-gap/{country}``: the dearest and cheapest regions. Plan: See the
        plans."""
        return self._get("/v1/analysis/regional-gap/{country}", country=country, basket=basket, group=group,
                         month=month, min_priced=min_priced, currency=currency, lang=lang)

    def basket_compare(self, cities: Union[str, Sequence[str]], *, basket: Optional[str] = None,
                       month: Optional[str] = None, rank: Optional[str] = None, min_priced: Optional[float] = None,
                       lang: Optional[str] = None) -> R:
        """``GET /v1/analysis/basket-compare``: one basket across cities. Plan: See the plans."""
        return self._get("/v1/analysis/basket-compare", cities=cities, basket=basket, month=month, rank=rank,
                         min_priced=min_priced, lang=lang)

    def price_drivers(self, item: str, country: str, *, months: Optional[int] = None, kind: Optional[str] = None,
                      month: Optional[str] = None, lang: Optional[str] = None) -> R:
        """``GET /v1/analysis/price-drivers/{item}``: what moved a price: world prices, currency, fuel or
        season. Plan: See the plans."""
        return self._get("/v1/analysis/price-drivers/{item}", item=item, country=country, months=months, kind=kind,
                         month=month, lang=lang)


class Places(_Resource[R]):
    """Countries, regions and cities."""

    def countries(self, *, kind: Optional[str] = None, continent: Optional[str] = None, grade: Optional[str] = None,
                  held: Optional[bool] = None, q: Optional[str] = None, lang: Optional[str] = None,
                  sort: Optional[str] = None, limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/countries``: every country, and how much is held for it. Plan: Free."""
        return self._get("/v1/countries", kind=kind, continent=continent, grade=grade, held=held, q=q, lang=lang,
                         sort=sort, limit=limit, cursor=cursor)

    def country(self, country: str, *, lang: Optional[str] = None) -> R:
        """``GET /v1/countries/{country}``: one country. Plan: Free."""
        return self._get("/v1/countries/{country}", country=country, lang=lang)

    def regions(self, country: str, *, priced: Optional[bool] = None, kind: Optional[str] = None,
                q: Optional[str] = None, lang: Optional[str] = None, sort: Optional[str] = None,
                limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/countries/{country}/regions``: the regions of a country, priced or not. Plan: Free."""
        return self._get("/v1/countries/{country}/regions", country=country, priced=priced, kind=kind, q=q, lang=lang,
                         sort=sort, limit=limit, cursor=cursor)

    def region(self, region: str, *, lang: Optional[str] = None) -> R:
        """``GET /v1/regions/{region}``: one region. Plan: Free."""
        return self._get("/v1/regions/{region}", region=region, lang=lang)

    def cities(self, country: Optional[str] = None, *, region: Optional[str] = None,
               min_population: Optional[int] = None, priced: Optional[bool] = None, kind: Optional[str] = None,
               near: Optional[str] = None, radius_km: Optional[float] = None, q: Optional[str] = None,
               lang: Optional[str] = None, sort: Optional[str] = None, limit: Optional[int] = None,
               cursor: Optional[str] = None) -> R:
        """``GET /v1/cities``: cities by country, size or distance. Plan: Free."""
        return self._get("/v1/cities", country=country, region=region, min_population=min_population, priced=priced,
                         kind=kind, near=near, radius_km=radius_km, q=q, lang=lang, sort=sort, limit=limit,
                         cursor=cursor)


class Reference(_Resource[R]):
    """Currencies, units and languages."""

    def currencies(self, *, country: Optional[str] = None, active: Optional[bool] = None, q: Optional[str] = None,
                   lang: Optional[str] = None, limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/currencies``: currencies with their newest rate. Plan: Free."""
        return self._get("/v1/currencies", country=country, active=active, q=q, lang=lang, limit=limit, cursor=cursor)

    def fx(self, currency: str, month: str, *, to: Optional[str] = None) -> R:
        """``GET /v1/fx/{currency}/{month}``: a currency's rate in a month. Plan: Free."""
        return self._get("/v1/fx/{currency}/{month}", currency=currency, month=month, to=to)

    def units(self, *, kind: Optional[str] = None, country: Optional[str] = None, food: Optional[str] = None,
              q: Optional[str] = None, lang: Optional[str] = None, limit: Optional[int] = None,
              cursor: Optional[str] = None) -> R:
        """``GET /v1/units``: units and pack sizes, and what they convert to. Plan: Free."""
        return self._get("/v1/units", kind=kind, country=country, food=food, q=q, lang=lang, limit=limit,
                         cursor=cursor)

    def languages(self, *, lang: Optional[str] = None) -> R:
        """``GET /v1/languages``: the languages that names come in. Plan: Free."""
        return self._get("/v1/languages", lang=lang)


class Coverage(_Resource[R]):
    """What is held."""

    def list(self, *, country: Optional[Union[str, Sequence[str]]] = None, continent: Optional[str] = None,
             kind: Optional[Union[str, Sequence[str]]] = None, limit: Optional[int] = None,
             cursor: Optional[str] = None) -> R:
        """``GET /v1/coverage``: what is held for each country, and since when. Plan: Free."""
        return self._get("/v1/coverage", country=country, continent=continent, kind=kind, limit=limit, cursor=cursor)

    def common(self, countries: Union[str, Sequence[str]], *, foods: Optional[Union[str, Sequence[str]]] = None,
               group: Optional[str] = None, month: Optional[str] = None, kind: Optional[str] = None,
               carry: Optional[int] = None, min_places: Optional[int] = None, min_countries: Optional[int] = None,
               lang: Optional[str] = None, limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/coverage/common``: the foods priced in every country you name. Plan: Free."""
        return self._get("/v1/coverage/common", countries=countries, foods=foods, group=group, month=month, kind=kind,
                         carry=carry, min_places=min_places, min_countries=min_countries, lang=lang, limit=limit,
                         cursor=cursor)

    def status(self, *, kind: Optional[str] = None, country: Optional[str] = None, state: Optional[str] = None,
               limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/status``: how fresh each part of the record is. Plan: Free."""
        return self._get("/v1/status", kind=kind, country=country, state=state, limit=limit, cursor=cursor)


class Faq(_Resource[R]):
    """Questions and answers about the API."""

    def list(self, q: Optional[str] = None, *, group: Optional[str] = None, per_page: Optional[int] = None,
             page: Optional[int] = None) -> R:
        """``GET /v1/faq``: the questions people ask, with their answers. Plan: Free."""
        return self._get("/v1/faq", q=q, group=group, per_page=per_page, page=page)

    def get(self, question: str) -> R:  # noqa: A002
        """``GET /v1/faq/{id}``: one question and its answer. Plan: Free."""
        return self._get("/v1/faq/{id}", id=question)


class Account(_Resource[R]):
    """Your key."""

    def usage(self, *, days: Optional[int] = None) -> R:
        """``GET /v1/usage``: the plan, the calls used and left. Never counted. Plan: Free."""
        return self._get("/v1/usage", days=days)

    def alerts(self, *, state: Optional[str] = None, item: Optional[str] = None, country: Optional[str] = None,
               limit: Optional[int] = None, cursor: Optional[str] = None) -> R:
        """``GET /v1/alerts``: your price alerts. Plan: Free."""
        return self._get("/v1/alerts", state=state, item=item, country=country, limit=limit, cursor=cursor)
