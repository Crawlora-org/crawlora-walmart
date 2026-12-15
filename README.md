# Walmart clients for Crawlora

Official Crawlora client packages for the hosted Walmart API. Access 3 API endpoints covering product search, product details, and customer reviews from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Walmart locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Walmart or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/walmart`](javascript/README.md)
- Python: [`crawlora-walmart`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-walmart`](go.mod)
- Ruby: [`crawlora-walmart`](ruby/README.md)
- Java: [`net.crawlora:crawlora-walmart:0.1.0`](java/README.md)
- PHP: [`crawlora/walmart`](php/README.md)
- Rust: [`crawlora-walmart`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 3 selected public Walmart API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/walmart/product/{item_id}` | `walmart-product` | Get a Walmart product |
| `GET` | `/walmart/product/{item_id}/reviews` | `walmart-product-reviews` | Get Walmart product reviews |
| `GET` | `/walmart/search` | `walmart-search` | Search Walmart products |

## License

MIT. See [LICENSE](LICENSE).
