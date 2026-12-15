from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelWalmartSearchResponseDoc = TypedDict('ModelWalmartSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelWalmartSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelWalmartSearchResponse = TypedDict('ModelWalmartSearchResponse', {
    'extras': NotRequired[dict[str, Any]],
    'items': NotRequired[list[ModelWalmartProductSummary]],
    'page': NotRequired[int],
    'query': NotRequired[str],
    'total_results': NotRequired[int],
}, total=False)

ModelWalmartProductSummary = TypedDict('ModelWalmartProductSummary', {
    'availability': NotRequired[str],
    'brand': NotRequired[str],
    'canonical_url': NotRequired[str],
    'currency': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'image': NotRequired[str],
    'images': NotRequired[list[str]],
    'is_sponsored': NotRequired[bool],
    'item_id': NotRequired[str],
    'price': NotRequired[float],
    'price_text': NotRequired[str],
    'product_id': NotRequired[str],
    'rating': NotRequired[float],
    'review_count': NotRequired[int],
    'seller_name': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelWalmartReviewsResponseDoc = TypedDict('ModelWalmartReviewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelWalmartReviewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelWalmartReviewsResponse = TypedDict('ModelWalmartReviewsResponse', {
    'average_rating': NotRequired[float],
    'extras': NotRequired[dict[str, Any]],
    'item_id': NotRequired[str],
    'rating_counts': NotRequired[ModelWalmartRatingBreakdown],
    'recommended_percent': NotRequired[float],
    'reviews': NotRequired[list[ModelWalmartReview]],
    'reviews_with_text_count': NotRequired[int],
    'top_negative_review': NotRequired[ModelWalmartReview],
    'top_positive_review': NotRequired[ModelWalmartReview],
    'total_review_count': NotRequired[int],
}, total=False)

ModelWalmartReview = TypedDict('ModelWalmartReview', {
    'author': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'negative_feedback': NotRequired[int],
    'positive_feedback': NotRequired[int],
    'rating': NotRequired[float],
    'review_id': NotRequired[str],
    'submission_date': NotRequired[str],
    'text': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelWalmartRatingBreakdown = TypedDict('ModelWalmartRatingBreakdown', {
    'five_star': NotRequired[int],
    'four_star': NotRequired[int],
    'one_star': NotRequired[int],
    'three_star': NotRequired[int],
    'two_star': NotRequired[int],
}, total=False)

ModelWalmartProductResponseDoc = TypedDict('ModelWalmartProductResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelWalmartProduct],
    'msg': NotRequired[str],
}, total=False)

ModelWalmartProduct = TypedDict('ModelWalmartProduct', {
    'attributes': NotRequired[dict[str, str]],
    'availability': NotRequired[str],
    'brand': NotRequired[str],
    'canonical_url': NotRequired[str],
    'category': NotRequired[str],
    'currency': NotRequired[str],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'highlights': NotRequired[list[str]],
    'image': NotRequired[str],
    'images': NotRequired[list[str]],
    'is_sponsored': NotRequired[bool],
    'item_id': NotRequired[str],
    'price': NotRequired[float],
    'price_text': NotRequired[str],
    'product_id': NotRequired[str],
    'rating': NotRequired[float],
    'review_count': NotRequired[int],
    'seller_name': NotRequired[str],
    'title': NotRequired[str],
    'variants': NotRequired[list[ModelWalmartProductSummary]],
}, total=False)

WalmartProductResponse = ModelWalmartProductResponseDoc
WalmartProductParams = TypedDict('WalmartProductParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'item_id': Required[str],
}, total=False)

WalmartProductReviewsResponse = ModelWalmartReviewsResponseDoc
WalmartProductReviewsParams = TypedDict('WalmartProductReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'item_id': Required[str],
}, total=False)

WalmartSearchResponse = ModelWalmartSearchResponseDoc
WalmartSearchParams = TypedDict('WalmartSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['best_match', 'price_low', 'price_high', 'best_seller', 'new_arrivals', 'rating_high']],
}, total=False)

class WalmartGroup:
    @overload
    def product(self, **params: Unpack[WalmartProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[WalmartProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[WalmartProductDefaultParams]) -> WalmartProductResponse: ...
    @overload
    def product_reviews(self, **params: Unpack[WalmartProductReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def product_reviews(self, **params: Unpack[WalmartProductReviewsTextResponseParams]) -> str: ...
    @overload
    def product_reviews(self, **params: Unpack[WalmartProductReviewsDefaultParams]) -> WalmartProductReviewsResponse: ...
    @overload
    def search(self, **params: Unpack[WalmartSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[WalmartSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[WalmartSearchDefaultParams]) -> WalmartSearchResponse: ...

OperationId = Literal[
    'walmart-product',
    'walmart-product-reviews',
    'walmart-search',
]

class CrawloraClient:
    walmart: WalmartGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['walmart-product'],
        params: WalmartProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WalmartProductResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['walmart-product-reviews'],
        params: WalmartProductReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WalmartProductReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['walmart-search'],
        params: WalmartSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WalmartSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['walmart-product'],
        params: WalmartProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WalmartProductResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['walmart-product-reviews'],
        params: WalmartProductReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WalmartProductReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['walmart-search'],
        params: WalmartSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> WalmartSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class WalmartClient(CrawloraClient):
    def __enter__(self) -> WalmartClient: ...
    @overload
    def product(self, **params: Unpack[WalmartProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[WalmartProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[WalmartProductDefaultParams]) -> WalmartProductResponse: ...
    @overload
    def product_reviews(self, **params: Unpack[WalmartProductReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def product_reviews(self, **params: Unpack[WalmartProductReviewsTextResponseParams]) -> str: ...
    @overload
    def product_reviews(self, **params: Unpack[WalmartProductReviewsDefaultParams]) -> WalmartProductReviewsResponse: ...
    @overload
    def search(self, **params: Unpack[WalmartSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[WalmartSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[WalmartSearchDefaultParams]) -> WalmartSearchResponse: ...

class AsyncWalmartClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncWalmartClient: ...
    walmart: _AsyncWalmartGroup
    @overload
    async def product(self, **params: Unpack[WalmartProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[WalmartProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[WalmartProductDefaultParams]) -> WalmartProductResponse: ...
    @overload
    async def product_reviews(self, **params: Unpack[WalmartProductReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def product_reviews(self, **params: Unpack[WalmartProductReviewsTextResponseParams]) -> str: ...
    @overload
    async def product_reviews(self, **params: Unpack[WalmartProductReviewsDefaultParams]) -> WalmartProductReviewsResponse: ...
    @overload
    async def search(self, **params: Unpack[WalmartSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[WalmartSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[WalmartSearchDefaultParams]) -> WalmartSearchResponse: ...

class _AsyncWalmartGroup:
    @overload
    async def product(self, **params: Unpack[WalmartProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[WalmartProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[WalmartProductDefaultParams]) -> WalmartProductResponse: ...
    @overload
    async def product_reviews(self, **params: Unpack[WalmartProductReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def product_reviews(self, **params: Unpack[WalmartProductReviewsTextResponseParams]) -> str: ...
    @overload
    async def product_reviews(self, **params: Unpack[WalmartProductReviewsDefaultParams]) -> WalmartProductReviewsResponse: ...
    @overload
    async def search(self, **params: Unpack[WalmartSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[WalmartSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[WalmartSearchDefaultParams]) -> WalmartSearchResponse: ...

WalmartProductDefaultParams = TypedDict('WalmartProductDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'item_id': Required[str],
}, total=False)

WalmartProductTextResponseParams = TypedDict('WalmartProductTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'item_id': Required[str],
}, total=False)

WalmartProductStreamParams = TypedDict('WalmartProductStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'item_id': Required[str],
}, total=False)

WalmartProductReviewsDefaultParams = TypedDict('WalmartProductReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'item_id': Required[str],
}, total=False)

WalmartProductReviewsTextResponseParams = TypedDict('WalmartProductReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'item_id': Required[str],
}, total=False)

WalmartProductReviewsStreamParams = TypedDict('WalmartProductReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'item_id': Required[str],
}, total=False)

WalmartSearchDefaultParams = TypedDict('WalmartSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['best_match', 'price_low', 'price_high', 'best_seller', 'new_arrivals', 'rating_high']],
}, total=False)

WalmartSearchTextResponseParams = TypedDict('WalmartSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['best_match', 'price_low', 'price_high', 'best_seller', 'new_arrivals', 'rating_high']],
}, total=False)

WalmartSearchStreamParams = TypedDict('WalmartSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['best_match', 'price_low', 'price_high', 'best_seller', 'new_arrivals', 'rating_high']],
}, total=False)
