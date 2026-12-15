# crawlora-walmart — Walmart API client for Python

Python client for Crawlora's hosted Walmart API. It exposes 3 API endpoints covering product search, product details, and customer reviews. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-python-homepage); the package does not run a browser or scrape
Walmart locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Walmart or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-python-pricing)

## Install

```sh
python -m pip install crawlora-walmart
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_walmart import WalmartClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with WalmartClient(api_key=api_key) as client:
    result_1 = client.search(q='coffee filters')
    print(result_1)
    result_2 = client.product(item_id='5689919121')
    print(result_2)
```

The package also exports `Client` as an alias for `WalmartClient`. Operation
methods are available directly in snake_case and through the `walmart`
group. The async package client is `AsyncWalmartClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-walmart/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-walmart/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_walmart import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(q='coffee filters')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-walmart/blob/main/examples/python.py) for a complete usage example.

## Supported Walmart API endpoints

This package exposes every route below through direct snake_case methods and the `walmart` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-walmart/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/walmart/product/{item_id}` | `walmart-product` | Get a Walmart product |
| `GET` | `/walmart/product/{item_id}/reviews` | `walmart-product-reviews` | Get Walmart product reviews |
| `GET` | `/walmart/search` | `walmart-search` | Search Walmart products |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
