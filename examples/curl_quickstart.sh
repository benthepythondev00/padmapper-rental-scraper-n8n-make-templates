#!/usr/bin/env bash
set -euo pipefail

: "${RAPIDAPI_KEY:?Set RAPIDAPI_KEY first}"

curl -sS --request POST \
  --url "https://padmapper-rental-scraper.p.rapidapi.com/" \
  --header "Content-Type: application/json" \
  --header "x-rapidapi-host: padmapper-rental-scraper.p.rapidapi.com" \
  --header "x-rapidapi-key: ${RAPIDAPI_KEY}" \
  --data '{"locations":["austin-tx"],"propertyType":"apartments","minPrice":1400,"maxPrice":3200,"minBeds":1,"maxListings":5,"includePhotos":true}'
