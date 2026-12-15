import { WalmartClient } from "../src/index.js";

const client = new WalmartClient({ apiKey: "test-key" });
void client.product({"item_id": "sample"});
void client.request("walmart-product", {"item_id": "sample"});
const streamResponse: Promise<Response> = client.request("walmart-product", {"item_id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("walmart-product", {"item_id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.product({"item_id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("walmart-product", {"item_id": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("walmart-product", {"item_id": "sample"}, { responseType: "text" });
void rawText;



// @ts-expect-error The selected operation requires its documented params.
void client.product();
