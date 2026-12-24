#!/usr/bin/env python3
"""Minimal zero-dependency Python client for PadMapper Rental Scraper on RapidAPI."""
import json
import os
import sys
import urllib.request

api_key = os.environ.get("RAPIDAPI_KEY", "").strip()
if not api_key:
    raise SystemExit("Set RAPIDAPI_KEY first.")

location = sys.argv[1] if len(sys.argv) > 1 else "austin-tx"
property_type = sys.argv[2] if len(sys.argv) > 2 else "apartments"
max_listings = max(1, min(20, int(sys.argv[3]) if len(sys.argv) > 3 else 5))

payload = json.dumps(
    {
        "locations": [location],
        "propertyType": property_type,
        "maxListings": max_listings,
        "includePhotos": True,
    }
).encode("utf-8")

req = urllib.request.Request(
    "https://padmapper-rental-scraper.p.rapidapi.com/",
    data=payload,
    method="POST",
    headers={
        "Content-Type": "application/json",
        "x-rapidapi-host": "padmapper-rental-scraper.p.rapidapi.com",
        "x-rapidapi-key": api_key,
    },
)

with urllib.request.urlopen(req, timeout=120) as resp:
    rows = json.loads(resp.read().decode("utf-8"))

print(json.dumps(rows, indent=2))
