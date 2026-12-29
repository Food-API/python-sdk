"""The official Python client for the Food API (https://foodapi.net).

Grocery, wholesale and menu prices by region and month, food inflation, markets, nutrition and recipes.

>>> from foodapi import Client
>>> food = Client("...")
>>> for row in food.prices.latest("KE").items():
...     print(row["item"]["name"], row["price"]["local"], row["price"]["currency"])
"""

from ._client import BASE_URL, AsyncClient, Client
from ._errors import (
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
from ._response import AsyncResponse, RateLimit, Response
from ._version import __version__

__all__ = [
    "Client",
    "AsyncClient",
    "Response",
    "AsyncResponse",
    "RateLimit",
    "BASE_URL",
    "FoodAPIError",
    "ConnectionError",
    "APIError",
    "AuthenticationError",
    "UpgradeRequiredError",
    "NotFoundError",
    "ValidationError",
    "RateLimitError",
    "QuotaExceededError",
    "ServerError",
    "__version__",
]
