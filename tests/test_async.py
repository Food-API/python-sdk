from __future__ import annotations

import pytest

from foodapi import QuotaExceededError


@pytest.mark.asyncio
async def test_pages_and_filters(afood, q):
    q.page([1], next="c_2")
    q.page([2], next=None)
    page = await afood.prices.list(country="KE")
    assert [m async for m in page.items()] == [1, 2]
    assert q.query() == {"country": "KE", "cursor": "c_2"}


@pytest.mark.asyncio
async def test_items_stop_at_max_without_fetching_more(afood, q):
    q.page([1, 2, 3], next="c_2")
    page = await afood.foods.groups()
    assert [m async for m in page.items(max=2)] == [1, 2] and len(q.requests) == 1
    assert page.has_more


@pytest.mark.asyncio
async def test_waits_out_the_minute_but_not_the_quota(afood, q, slept):
    q.error(429, "rate_limited", {"retry-after": "2"})
    q.page({"name": "Rice"})
    assert (await afood.foods.get("fd1r9c4m2ric"))["name"] == "Rice"
    q.error(429, "over_limit", {"retry-after": "2"})
    with pytest.raises(QuotaExceededError):
        await afood.foods.get("fd1r9c4m2ric")
    assert slept == [2.0]
