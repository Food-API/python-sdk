from __future__ import annotations

import httpx
import pytest

import foodapi
from foodapi import (
    APIError,
    AuthenticationError,
    ConnectionError,
    NotFoundError,
    QuotaExceededError,
    RateLimitError,
    ServerError,
    FoodAPIError,
    UpgradeRequiredError,
    ValidationError,
)


def test_sends_the_key_as_a_bearer_token_and_never_in_the_address(food, q):
    q.page({})
    food.account.usage()
    r = q.requests[0]
    assert r.headers["Authorization"] == "Bearer key_test"
    assert str(r.url) == "https://api.foodapi.net/v1/usage"
    assert "key_test" not in repr(food)


def test_a_missing_key_is_refused_before_any_call(monkeypatch):
    monkeypatch.delenv("FOOD_API_KEY", raising=False)
    for key in (None, "", "  "):
        with pytest.raises(FoodAPIError, match="free key"):
            foodapi.Client(key)


def test_the_key_can_come_from_the_environment(monkeypatch):
    monkeypatch.setenv("FOOD_API_KEY", " key_env ")
    assert foodapi.Client()._headers["Authorization"] == "Bearer key_env"


def test_values_are_sent_as_the_api_reads_them(food, q):
    q.page([])
    food.prices.list("KE", from_month="2026-08", to_month="2026-09", limit=10)
    assert q.query() == {"country": "KE", "from": "2026-08", "to": "2026-09", "limit": "10"}
    q.page([])
    food.prices.series("rice", "KE", from_month="2026-01", to_month="2026-09")
    assert (q.path(), q.query()) == ("/v1/prices/rice/series", {"country": "KE", "from": "2026-01", "to": "2026-09"})
    q.page([])
    food.baskets.get("staples", ["KE", "TH"])
    assert (q.path(), q.query()) == ("/v1/baskets/staples", {"countries": "KE,TH"})
    q.page([])
    food.reference.fx("THB", "2026-09", to="EUR")
    assert (q.path(), q.query()) == ("/v1/fx/THB/2026-09", {"to": "EUR"})


def test_ids_are_escaped_and_required(food, q):
    q.page({})
    food.foods.get("a/b c?")
    assert q.path() == "/v1/foods/a%2Fb%20c%3F"
    with pytest.raises(ValueError, match="food is required"):
        food.foods.get("")


def test_an_answer_behaves_like_its_data(food, q):
    q.json(200, {"id": "fd_1", "name": "Rice", "unit": None}, {"x-calls-left": "981", "x-calls-reset": "2027-01-01T00:00:00Z"})
    p = food.foods.get("rice")
    assert p["name"] == "Rice" and p.get("umpire", "-") == "-" and "name" in p
    assert p.rate_limit == foodapi.RateLimit(981, "2027-01-01T00:00:00Z") == food.last_rate_limit
    assert p.to_dict() == {"data": {"id": "fd_1", "name": "Rice", "unit": None}, "meta": {}}
    assert list(p.items()) == [] and not p.has_more


def test_one_record_inside_data_is_that_record(food, q):
    q.json(200, {"data": {"country": "GB", "name": "United Kingdom"}}, {"x-calls-left": "unlimited"})
    c = food.places.country("GB")
    assert c["name"] == "United Kingdom" and c.rate_limit == foodapi.RateLimit(None, None)


def test_questions_go_by_page_number(food, q):
    q.json(200, {"data": [{"id": "a"}], "meta": {"total": 2, "page": 1, "next_page": 2}})
    q.json(200, {"data": [{"id": "b"}], "meta": {"total": 2, "page": 2, "next_page": None}})
    assert [x["id"] for x in food.faq.list("key").items()] == ["a", "b"] and q.query() == {"q": "key", "page": "2"}


def test_a_list_keeps_what_is_said_beside_it(food, q):
    q.json(200, {"have": ["egg"], "unknown": [], "data": [1], "count": 1, "next": None})
    r = food.recipes.from_ingredients(["egg", "milk"])
    assert r.data == [1] and r.meta["have"] == ["egg"] and q.query() == {"have": "egg,milk"}


def test_items_walk_every_page_with_the_same_filters(food, q):
    q.page([1, 2], next="c_2")
    q.page([3], next=None)
    assert list(food.prices.list(country="KE").items()) == [1, 2, 3]
    assert q.query() == {"country": "KE", "cursor": "c_2"}


def test_a_path_keeps_its_ids_on_the_next_page(food, q):
    q.page([1], next="c_2")
    q.page([2])
    assert list(food.prices.countries("rice").items()) == [1, 2]
    assert (q.path(), q.query()) == ("/v1/prices/rice/countries", {"cursor": "c_2"})


def test_items_stop_at_max_without_fetching_more(food, q):
    q.page([1, 2, 3], next="c_2")
    assert list(food.foods.groups().items(max=3)) == [1, 2, 3]
    assert list(foodapi.Response([1], {}, httpx.Response(200)).items(max=0)) == []
    assert len(q.requests) == 1


def test_rows_beside_other_details_are_found(food, q):
    q.page({"item": {"name": "Rice"}, "months": [{"n": 1}, {"n": 2}]}, next="c_2")
    q.page({"item": {"name": "Rice"}, "months": [{"n": 3}]}, next=None)
    rice = food.prices.series("rice", "KE")
    assert rice["item"]["name"] == "Rice" and rice.meta == {"next": "c_2"} and [x["n"] for x in rice.items()] == [1, 2, 3]
    q.page({"countries": ["KE", "TH"], "foods": [{"n": 1}]}, next=None)
    assert [x["n"] for x in food.coverage.common(["KE", "TH"]).items()] == [1]


def test_a_count_named_matches_is_not_taken_for_rows(food, q):
    q.page({"id": "fd_1", "name": "Rice", "also": ["paddy"], "items": 214})
    assert list(food.foods.get("rice").items()) == []


def test_a_cursor_that_never_moves_cannot_loop_for_ever(food, q):
    for _ in range(3):
        q.page([], next="c_same")
    assert list(food.prices.list("KE").items()) == []
    assert len(q.requests) == 2


@pytest.mark.parametrize("status,code,cls", [
    (400, "bad_param", ValidationError),
    (401, "no_key", AuthenticationError),
    (403, "outside_plan", UpgradeRequiredError),
    (404, "not_found", NotFoundError),
    (405, "bad_request", APIError),
    (409, "basket_limit", APIError),
    (503, "not_ready", ServerError),
    (429, "over_limit", QuotaExceededError),
])
def test_errors_become_exceptions_at_once(food, q, slept, status, code, cls):
    q.error(status, code, {"retry-after": "5"}, param="item")
    with pytest.raises(cls) as e:
        food.foods.get("mt_1")
    assert (type(e.value), e.value.status, e.value.code) == (cls, status, code)
    assert str(e.value) == "Said plainly." and e.value.param == "item"
    assert slept == [] and len(q.requests) == 1


def test_an_error_page_that_is_not_json_is_still_an_error(food, q):
    q.answers = [httpx.Response(502, text="<html>") for _ in range(3)]
    with pytest.raises(ServerError):
        food.account.usage()
    q.answers = [httpx.Response(200, text="<html>")]
    with pytest.raises(APIError) as e:
        food.account.usage()
    assert e.value.code == "bad_response"


def test_too_many_at_once_waits_as_long_as_the_api_says(food, q, slept):
    q.error(429, "rate_limited", {"retry-after": "7"})
    q.page([])
    food.foods.groups()
    assert slept == [7.0]


def test_a_wait_longer_than_allowed_is_raised_not_slept(food, q, slept):
    q.error(429, "rate_limited", {"retry-after": "3600"})
    with pytest.raises(RateLimitError) as e:
        food.foods.groups()
    assert e.value.retry_after == 3600 and slept == []


def test_server_errors_and_lost_connections_are_retried_then_raised(food, q, slept):
    q.error(503, "server_error")
    q.answers.append(httpx.ConnectError("reset"))
    q.page([5])
    assert food.foods.groups().data == [5] and len(slept) == 2
    q.answers = [httpx.ConnectError("down")] * 3
    with pytest.raises(ConnectionError):
        food.foods.groups()


def test_any_path_can_be_asked_for_directly(food, q):
    q.page({})
    food.get("v1/foods/{food}/nutrition", {"food": "rice", "form": "white"})
    assert (q.path(), q.query()) == ("/v1/foods/rice/nutrition", {"form": "white"})
