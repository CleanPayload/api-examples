#!/usr/bin/env node
// Convert a web page to clean Markdown with the CleanPayload Webpage to Markdown API.
//
// Usage:
//   export RAPIDAPI_KEY="your-rapidapi-key"
//   node webpage_to_markdown.mjs [URL]
//
// Requires Node.js 18+ (built-in fetch) and no npm packages.
// Docs: https://rapidapi.com/clearstacklabs/api/webpage-to-markdown-article-extractor

const HOST = "webpage-to-markdown-article-extractor.p.rapidapi.com";
const DEFAULT_URL = "https://example.com";

const apiKey = (process.env.RAPIDAPI_KEY ?? "").trim();
if (!apiKey) {
  console.error("Set the RAPIDAPI_KEY environment variable first.");
  process.exit(1);
}

const url = process.argv[2] ?? DEFAULT_URL;
const endpoint = new URL(`https://${HOST}/v1/markdown`);
endpoint.searchParams.set("url", url);
endpoint.searchParams.set("include_links", "true");
endpoint.searchParams.set("include_images", "false");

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
  console.log(JSON.stringify(JSON.parse(body), null, 2));
} catch (err) {
  console.error(`Request failed: ${err.message}`);
  process.exit(1);
}
