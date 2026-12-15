import { WalmartClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new WalmartClient({ apiKey });

  const search = await client.search({ q: "coffee filters" });
  console.log("search", search);
  const product = await client.product({ item_id: "5689919121" });
  console.log("product", product);
