"""Typed Walmart client for the Crawlora hosted API."""

from .platform import WalmartClient, AsyncWalmartClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = WalmartClient
AsyncClient = AsyncWalmartClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Walmart'
PLATFORM = 'walmart'
CONTRACT_REVISION = 'sha256:3938944c342b690756f9bad5300e68e33a7be46ad5f6d79bfd6d20891c852cb5'

__all__ = [
    "WalmartClient", "AsyncWalmartClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
