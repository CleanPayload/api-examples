#!/usr/bin/env bash
# Copy-paste curl examples for five CleanPayload APIs on RapidAPI.
#
#   export RAPIDAPI_KEY="your-rapidapi-key"
#   bash curl/examples.sh
#
# Each response is pretty-printed with python3 if it is installed.

set -euo pipefail

: "${RAPIDAPI_KEY:?Set RAPIDAPI_KEY first}"

pretty() {
  if command -v python3 >/dev/null 2>&1; then
    python3 -m json.tool
  else
    cat
  fi
}

echo "== Webpage to Markdown & Article Extractor =="
curl -sS --get "https://webpage-to-markdown-article-extractor.p.rapidapi.com/v1/markdown" \
  --data-urlencode "url=https://example.com" \
  --data-urlencode "include_links=true" \
  -H "X-RapidAPI-Key: ${RAPIDAPI_KEY}" \
  -H "X-RapidAPI-Host: webpage-to-markdown-article-extractor.p.rapidapi.com" | pretty

echo "== Domain & Email Health =="
curl -sS --get "https://domain-email-health1.p.rapidapi.com/v1/email-auth" \
  --data-urlencode "domain=github.com" \
  -H "X-RapidAPI-Key: ${RAPIDAPI_KEY}" \
  -H "X-RapidAPI-Host: domain-email-health1.p.rapidapi.com" | pretty

echo "== SEC EDGAR Company & Filings =="
curl -sS --get "https://sec-edgar-company-filings1.p.rapidapi.com/v1/filings" \
  --data-urlencode "ticker=AAPL" \
  --data-urlencode "form=10-K" \
  --data-urlencode "limit=5" \
  -H "X-RapidAPI-Key: ${RAPIDAPI_KEY}" \
  -H "X-RapidAPI-Host: sec-edgar-company-filings1.p.rapidapi.com" | pretty

echo "== URL Metadata & Tech Stack =="
curl -sS --get "https://url-metadata-tech-stack.p.rapidapi.com/v1/tech" \
  --data-urlencode "url=https://stripe.com" \
  -H "X-RapidAPI-Key: ${RAPIDAPI_KEY}" \
  -H "X-RapidAPI-Host: url-metadata-tech-stack.p.rapidapi.com" | pretty

echo "== IP Geolocation & Threat Intel =="
curl -sS --get "https://ip-geolocation-threat-intel.p.rapidapi.com/v1/lookup" \
  --data-urlencode "ip=8.8.8.8" \
  -H "X-RapidAPI-Key: ${RAPIDAPI_KEY}" \
  -H "X-RapidAPI-Host: ip-geolocation-threat-intel.p.rapidapi.com" | pretty
