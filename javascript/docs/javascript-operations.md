# Crawlora Walmart JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `3`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| walmart | `walmart.product` | `walmart-product` | `GET /walmart/product/{item_id}` | `item_id` (path string required) | `ApiKeyAuth` | `WalmartProductResponse` |  |
| walmart | `walmart.productReviews` | `walmart-product-reviews` | `GET /walmart/product/{item_id}/reviews` | `item_id` (path string required) | `ApiKeyAuth` | `WalmartProductReviewsResponse` |  |
| walmart | `walmart.search` | `walmart-search` | `GET /walmart/search` | `q` (query string required)<br>`page` (query number)<br>`sort` (query "best_match" \| "price_low" \| "price_high" \| "best_seller" \| "new_arrivals" \| "rating_high") | `ApiKeyAuth` | `WalmartSearchResponse` |  |
