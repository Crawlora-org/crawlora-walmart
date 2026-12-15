# Walmart API endpoint reference and client usage

This reference lists all 3 public Walmart API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/walmart`, `crawlora-walmart`, and `crawlora-walmart` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Walmart locally; Crawlora is independent from and not endorsed by Walmart or its owners.

The package tracks the public API contract revision `sha256:3938944c342b690756f9bad5300e68e33a7be46ad5f6d79bfd6d20891c852cb5` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `walmart`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `product` | `product` | `walmart.product` | `GET /walmart/product/{item_id}` | `item_id` (path, required) | Get a Walmart product |
| `productReviews` | `product_reviews` | `walmart.product_reviews` | `GET /walmart/product/{item_id}/reviews` | `item_id` (path, required) | Get Walmart product reviews |
| `search` | `search` | `walmart.search` | `GET /walmart/search` | `q` (query, required), `page` (query, optional), `sort` (query, optional; values: `best_match`, `price_low`, `price_high`, `best_seller`, `new_arrivals`, `rating_high`) | Search Walmart products |

## Client forms

- JavaScript: import `WalmartClient` (also exported as `Client`) from `@crawlora-org/walmart`; use `new WalmartClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `WalmartClient` (also exported as `Client`) from `crawlora_walmart`; use `with WalmartClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncWalmartClient`, used with `async with` and `await`.
- Rust: add `crawlora-walmart` with Cargo; import `Client` and the generated operation parameter struct, then call `client.walmart.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-walmart/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
