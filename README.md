# PadMapper Rental Scraper n8n & Make Workflow Templates (MIT)

This repository provides three ready-to-import n8n workflows and three matching Make.com scenario blueprints for [PadMapper Rental Scraper](https://rapidapi.com/benthepythondev0/api/padmapper-rental-scraper) on RapidAPI. Each template calls `POST https://padmapper-rental-scraper.p.rapidapi.com/` with your `x-rapidapi-key` header and returns up to 20 structured US or Canadian rental listings per request (31 fields per row) without a headless browser, proxy pool, or PadMapper login.

- **API listing:** [PadMapper Rental Scraper on RapidAPI](https://rapidapi.com/benthepythondev0/api/padmapper-rental-scraper)
- **Endpoint:** `POST https://padmapper-rental-scraper.p.rapidapi.com/`
- **Companion MCP server:** [benthepythondev00/padmapper-rental-scraper-mcp](https://github.com/benthepythondev00/padmapper-rental-scraper-mcp)
- **License:** MIT (`LICENSE`)
- **Last verified:** 2026-12-24 (live HTTP 201 response, 5 Austin, TX apartments, 31 fields per listing)

## Included templates

| Template | n8n file | Make.com blueprint | What it automates |
|---|---|---|---|
| Rental Lead Scorer | `workflows/n8n/padmapper-rental-lead-scorer.json` | `workflows/make/padmapper-rental-lead-scorer.blueprint.json` | Scheduled city search, filters by minimum `lead_score`, ranks leads with contact phone and pet policy |
| Rent Change Monitor | `workflows/n8n/padmapper-rent-change-monitor.json` | `workflows/make/padmapper-rent-change-monitor.blueprint.json` | Daily `onlyChanges: true` monitor with a stable `monitorId` to alert on new listings and asking-rent drops |
| Pet-Friendly Comps Digest | `workflows/n8n/padmapper-pet-friendly-comps-digest.json` | `workflows/make/padmapper-pet-friendly-comps-digest.blueprint.json` | Daily scan for pet-friendly rentals (`pets_allowed`) with city median minimum rent benchmark |

## How to import into n8n (3 steps)

1. Subscribe to the free BASIC plan (10 requests per month, up to 200 listings) on [RapidAPI](https://rapidapi.com/benthepythondev0/api/padmapper-rental-scraper) and copy your `x-rapidapi-key`.
2. In n8n, set the `RAPIDAPI_KEY` environment variable (or replace `={{ $env.RAPIDAPI_KEY }}` in the HTTP Request node header with your RapidAPI credential).
3. Open a new workflow in n8n, select **Import from File**, and upload any JSON file from `workflows/n8n/`.

## How to import into Make.com (3 steps)

1. Open your Make.com dashboard and create a new Scenario.
2. Click the bottom toolbar menu (**...**), choose **Import Blueprint**, and upload any `.blueprint.json` file from `workflows/make/`.
3. Open module 1 (`HTTP - Make a request`) and replace `{{YOUR_RAPIDAPI_KEY}}` in the `x-rapidapi-key` header with your key from [RapidAPI](https://rapidapi.com/benthepythondev0/api/padmapper-rental-scraper).

## Copy-paste code quickstarts

### cURL (`examples/curl_quickstart.sh`)

```bash
curl --request POST \
  --url "https://padmapper-rental-scraper.p.rapidapi.com/" \
  --header "Content-Type: application/json" \
  --header "x-rapidapi-host: padmapper-rental-scraper.p.rapidapi.com" \
  --header "x-rapidapi-key: YOUR_RAPIDAPI_KEY" \
  --data '{"locations":["austin-tx"],"propertyType":"apartments","minPrice":1400,"maxPrice":3200,"minBeds":1,"maxListings":5,"includePhotos":true}'
```

### Node.js (`examples/search_rentals.mjs`) and Python (`examples/search_rentals.py`)

```bash
RAPIDAPI_KEY=YOUR_RAPIDAPI_KEY node examples/search_rentals.mjs austin-tx apartments 5
RAPIDAPI_KEY=YOUR_RAPIDAPI_KEY python3 examples/search_rentals.py austin-tx apartments 5
```

## Live sample response (verified 2026-12-24)

Full 5-listing JSON response is committed in `examples/live-sample-response.json`. Sample listing for `austin-tx` apartments (`minPrice: 1400`, `maxPrice: 3200`, `minBeds: 1`):

```json
{
  "source": "padmapper.com",
  "listing_id": 28784715,
  "name": "Mueller Flats Apartments",
  "address": "1071 Clayton Ln, Austin, TX 78723",
  "neighborhood": "Windsor Park",
  "price_min": 1197,
  "price_max": 1592,
  "beds_min": 2,
  "beds_max": 2,
  "baths_min": 2,
  "property_type": "Apartment",
  "pets_allowed": [
    "Cats",
    "Dogs"
  ],
  "phone": "(512) 910-7769",
  "lead_score": 44,
  "url": "https://www.padmapper.com/buildings/p11626/mueller-flats-apartments-at-1071-clayton-ln-austin-tx-78723"
}
```

## RapidAPI pricing and quotas

Prices verified on 2026-12-24 from [PadMapper Rental Scraper on RapidAPI](https://rapidapi.com/benthepythondev0/api/padmapper-rental-scraper/pricing):

| Plan | Monthly price | Requests / month | Max listings / month (at 20/request) |
|---|---|---|---|
| BASIC | $0.00 | 10 | 200 |
| PRO | $19.00 | 5,000 | 100,000 |
| ULTRA | $29.99 | 11,394 | 227,880 |
| MEGA | $99.00 | 28,000 | 560,000 |

## Run offline validation tests

```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```

The test suite validates every n8n workflow JSON, executes every n8n Code node in Node.js against `examples/live-sample-response.json`, validates every Make.com blueprint structure, and checks `schema.jsonld` and `llms.txt`.

## Frequently asked questions

### Do these workflows require a PadMapper account or headless browser?
No. All authentication is handled via your `x-rapidapi-key` header on RapidAPI. This repository is independent and not affiliated with PadMapper or Zumper.

### Can I connect Google Sheets, Airtable, or Slack to the output?
Yes. Every n8n Code node and Make.com `SetVariables` module outputs flat fields (`listing_id`, `name`, `address`, `neighborhood`, `price_min`, `price_max`, `beds_min`, `beds_max`, `pets_allowed`, `phone`, `lead_score`, `url`) ready to map into Google Sheets, Airtable, Notion, HubSpot, or Slack.

### Is there an MCP server for Claude, Cursor, or ChatGPT?
Yes. See the companion MIT-licensed MCP wrapper kit: [benthepythondev00/padmapper-rental-scraper-mcp](https://github.com/benthepythondev00/padmapper-rental-scraper-mcp).
