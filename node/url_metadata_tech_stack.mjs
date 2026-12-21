#!/usr/bin/env node
// Detect the technologies used by a website with the CleanPayload URL Metadata & Tech Stack API.
//
// Usage:
//   export RAPIDAPI_KEY="your-rapidapi-key"
//   node url_metadata_tech_stack.mjs [URL] [--json]
//
// Requires Node.js 18+ (built-in fetch) and no npm packages.
// Docs: https://rapidapi.com/clearstacklabs/api/url-metadata-tech-stack

const HOST = "url-metadata-tech-stack.p.rapidapi.com";
const DEFAULT_URL = "https://stripe.com";

const apiKey = (process.env.RAPIDAPI_KEY ?? "").trim();
if (!apiKey) {
  console.error("Set the RAPIDAPI_KEY environment variable first.");
  process.exit(1);
}

const args = process.argv.slice(2);
const asJson = args.includes("--json");
const url = args.find((arg) => arg !== "--json") ?? DEFAULT_URL;

const endpoint = new URL(`https://${HOST}/v1/tech`);
endpoint.searchParams.set("url", url);

let data;
try {
  const response = await fetch(endpoint, {
    headers: {
      "X-RapidAPI-Key": apiKey,
      "X-RapidAPI-Host": HOST,
      Accept: "application/json",
    },
    signal: AbortSignal.timeout(60_000),
  });
  const body = await response.text();
  if (!response.ok) {
    console.error(`HTTP ${response.status}: ${body}`);
    process.exit(1);
  }
  data = JSON.parse(body);
} catch (err) {
  console.error(`Request failed: ${err.message}`);
  process.exit(1);
}

if (asJson) {
  console.log(JSON.stringify(data, null, 2));
} else {
  console.log(`URL:          ${data.final_url ?? data.url}`);
  console.log(`Status:       ${data.status_code}`);
  console.log(`Technologies: ${data.count ?? (data.technologies ?? []).length}`);
  const categories = data.categories ?? {};
  for (const [category, names] of Object.entries(categories)) {
    console.log(`  ${category}: ${names.join(", ")}`);
  }
}
