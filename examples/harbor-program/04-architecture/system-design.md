# System design
Legacy order DB → nightly extract → transform (mapping rules) → cloud data platform → Northbeam fulfillment API.
Live orders after cutover write directly to the platform; Northbeam posts status back by webhook.
