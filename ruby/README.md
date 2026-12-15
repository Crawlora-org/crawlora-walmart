# Crawlora Walmart API client for Ruby (`crawlora-walmart`)

This Ruby gem calls Crawlora's hosted Walmart API at `https://api.crawlora.net/api/v1`. It exposes 3 endpoints covering product search, product details, and customer reviews; it does not call or scrape Walmart directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-ruby-pricing)

## Install

```ruby
gem "crawlora-walmart"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/walmart"

client = Crawlora::Walmart::Client.new
result = client.request("walmart-search", JSON.parse("{\"q\": \"coffee filters\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 3 API operations.

```ruby
client = Crawlora::Walmart::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Walmart API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-walmart/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/walmart/product/{item_id}` | `walmart-product` | Get a Walmart product |
| `GET` | `/walmart/product/{item_id}/reviews` | `walmart-product-reviews` | Get Walmart product reviews |
| `GET` | `/walmart/search` | `walmart-search` | Search Walmart products |

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-walmart) for account setup, the API operation reference, and release history.
