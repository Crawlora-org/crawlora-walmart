import os

from crawlora_walmart import WalmartClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with WalmartClient(api_key=api_key) as client:
    search = client.search(q='coffee filters')
    print('search', search)
    product = client.product(item_id='5689919121')
    print('product', product)
