#!/usr/bin/env node
const apiKey = process.env.RAPIDAPI_KEY;
if (!apiKey) {
  console.error("Set RAPIDAPI_KEY first.");
  process.exit(1);
}

const location = process.argv[2] || "austin-tx";
const propertyType = process.argv[3] || "apartments";
const maxListings = Math.min(20, Math.max(1, Number(process.argv[4] || 5)));

const resp = await fetch("https://padmapper-rental-scraper.p.rapidapi.com/", {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
    "x-rapidapi-host": "padmapper-rental-scraper.p.rapidapi.com",
    "x-rapidapi-key": apiKey,
  },
  body: JSON.stringify({
    locations: [location],
    propertyType,
    maxListings,
    includePhotos: true,
  }),
});

if (!resp.ok) {
  console.error(`HTTP ${resp.status}:`, await resp.text());
  process.exit(1);
}

const rows = await resp.json();
console.log(JSON.stringify(rows, null, 2));
