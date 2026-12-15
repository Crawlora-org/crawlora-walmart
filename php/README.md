# Crawlora Walmart API client for PHP (`crawlora/walmart`)

This PHP package calls Crawlora's hosted Walmart API at `https://api.crawlora.net/api/v1`. It exposes 3 endpoints covering product search, product details, and customer reviews. It does not call or scrape Walmart directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-php-pricing)

## Install

```sh
composer require crawlora/walmart
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Walmart\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("walmart-search", ['q' => 'coffee filters']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 3 API operations.

## Supported Walmart API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-walmart/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/walmart/product/{item_id}` | `walmart-product` | Get a Walmart product |
| `GET` | `/walmart/product/{item_id}/reviews` | `walmart-product-reviews` | Get Walmart product reviews |
| `GET` | `/walmart/search` | `walmart-search` | Search Walmart products |

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-walmart). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-walmart/blob/main/docs/usage.md).
