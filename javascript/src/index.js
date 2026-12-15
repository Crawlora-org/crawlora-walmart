import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class WalmartClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-walmart-js/0.1.0" });
    this["product"] = (...args) => this.request("walmart-product", ...args);
    this["productReviews"] = (...args) => this.request("walmart-product-reviews", ...args);
    this["search"] = (...args) => this.request("walmart-search", ...args);
  }
}

export { WalmartClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default WalmartClient;
