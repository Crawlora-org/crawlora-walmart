# @crawlora-org/walmart — Walmart API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Walmart API.
It exposes 3 API endpoints for product search, product details, and customer reviews through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-javascript-homepage). It does not run a browser or scrape Walmart locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Walmart or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-javascript-pricing)

## Install

```sh
npm install @crawlora-org/walmart
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=walmart-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { WalmartClient } from "@crawlora-org/walmart";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new WalmartClient({ apiKey });
const result1 = await client.search({ q: "coffee filters" });
console.log(result1);
const result2 = await client.product({ item_id: "5689919121" });
console.log(result2);
```

The client also exports `Client` as an alias for `WalmartClient`. Operation
methods are available directly in camelCase and through the `walmart`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-walmart/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-walmart/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Walmart API endpoints

This package exposes each route below as a direct method and through the `walmart` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-walmart/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/walmart/product/{item_id}` | `walmart-product` | Get a Walmart product |
| `GET` | `/walmart/product/{item_id}/reviews` | `walmart-product-reviews` | Get Walmart product reviews |
| `GET` | `/walmart/search` | `walmart-search` | Search Walmart products |

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
