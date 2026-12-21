# CleanPayload API examples

> **One key for all 15 APIs:** the [Direct All-Access API](https://cleanpayload.com/direct-api) gives you a single key for every CleanPayload API on `https://api.cleanpayload.com`, starting at **$5 one-time**. Using Cursor, Claude, or another AI agent? The [CleanPayload MCP Server](https://github.com/CleanPayload/mcp-server) exposes all 15 APIs as MCP tools with that same key.

Small, dependency-free examples for calling [CleanPayload](https://cleanpayload.com) APIs through RapidAPI. Each script uses only the standard library (Python 3) or the built-in `fetch` (Node.js 18+).

## Quickstart

1. Open the API on RapidAPI (links in the table below) and subscribe to a plan. Most listings have a free tier.
2. Copy your key from the RapidAPI dashboard and set it as an environment variable:

   ```bash
   export RAPIDAPI_KEY="your-rapidapi-key"
   ```

   Keep the key out of source code and git history. If you use a `.env` file, it is ignored by this repo's `.gitignore`.

3. Run an example:

   ```bash
   python3 python/webpage_to_markdown.py https://example.com
   node node/webpage_to_markdown.mjs https://example.com
   bash curl/examples.sh
   ```

Every request goes to the API's RapidAPI host and needs two headers:

```
X-RapidAPI-Key: $RAPIDAPI_KEY
X-RapidAPI-Host: <api host from the table below>
```

## Examples in this repo

| File | API | What it shows |
| --- | --- | --- |
| [`python/webpage_to_markdown.py`](python/webpage_to_markdown.py) | Webpage to Markdown & Article Extractor | Convert a page to Markdown and print the JSON response |
| [`python/domain_email_health.py`](python/domain_email_health.py) | Domain & Email Health | Summarize MX, SPF, DMARC, and BIMI for a domain |
| [`python/sec_edgar_filings.py`](python/sec_edgar_filings.py) | SEC EDGAR Company & Filings | List recent filings for a ticker, optionally filtered by form |
| [`node/webpage_to_markdown.mjs`](node/webpage_to_markdown.mjs) | Webpage to Markdown & Article Extractor | Same conversion from Node.js |
| [`node/url_metadata_tech_stack.mjs`](node/url_metadata_tech_stack.mjs) | URL Metadata & Tech Stack | Detect a site's technologies and group them by category |
| [`curl/examples.sh`](curl/examples.sh) | Five APIs | One curl request per API |

## APIs

| API | RapidAPI host | Example endpoint |
| --- | --- | --- |
| **Domain & DNS** | | |
| [Domain & Email Health](https://rapidapi.com/clearstacklabs/api/domain-email-health1) | `domain-email-health1.p.rapidapi.com` | `GET /v1/report` |
| [WHOIS, RDAP & Domain Age Lookup](https://rapidapi.com/clearstacklabs/api/whois-rdap-domain-age-lookup) | `whois-rdap-domain-age-lookup.p.rapidapi.com` | `GET /v1/lookup` |
| **Web Extraction** | | |
| [URL Metadata & Tech Stack](https://rapidapi.com/clearstacklabs/api/url-metadata-tech-stack) | `url-metadata-tech-stack.p.rapidapi.com` | `GET /v1/preview` |
| [Webpage to Markdown & Article Extractor](https://rapidapi.com/clearstacklabs/api/webpage-to-markdown-article-extractor) | `webpage-to-markdown-article-extractor.p.rapidapi.com` | `GET /v1/markdown` |
| [Website Contact & Social Extractor](https://rapidapi.com/clearstacklabs/api/website-contact-social-extractor) | `website-contact-social-extractor.p.rapidapi.com` | `GET /extract` |
| [Structured Data & Schema.org Extractor](https://rapidapi.com/clearstacklabs/api/structured-data-schema-org-extractor) | `structured-data-schema-org-extractor.p.rapidapi.com` | `GET /extract` |
| [RSS, Atom, Podcast & News Feed Parser](https://rapidapi.com/clearstacklabs/api/rss-atom-podcast-news-feed-parser) | `rss-atom-podcast-news-feed-parser.p.rapidapi.com` | `GET /parse` |
| [PDF to Markdown & Text Extractor](https://rapidapi.com/clearstacklabs/api/pdf-to-markdown-text-extractor) | `pdf-to-markdown-text-extractor.p.rapidapi.com` | `GET /v1/extract` |
| **Security & SEO** | | |
| [IP Geolocation & Threat Intel](https://rapidapi.com/clearstacklabs/api/ip-geolocation-threat-intel) | `ip-geolocation-threat-intel.p.rapidapi.com` | `GET /v1/lookup` |
| [Sitemap, Robots.txt & SEO Auditor](https://rapidapi.com/clearstacklabs/api/sitemap-robots-txt-seo-auditor) | `sitemap-robots-txt-seo-auditor.p.rapidapi.com` | `GET /audit` |
| [SSL/TLS Certificate & Security Headers Auditor](https://rapidapi.com/clearstacklabs/api/ssl-tls-certificate-security-headers-auditor) | `ssl-tls-certificate-security-headers-auditor.p.rapidapi.com` | `GET /audit` |
| [URL Redirect Chain & Link Auditor](https://rapidapi.com/clearstacklabs/api/url-redirect-chain-link-auditor) | `url-redirect-chain-link-auditor.p.rapidapi.com` | `GET /v1/trace` |
| **Data & Validation** | | |
| [Email Validator & Disposable Domain Checker](https://rapidapi.com/clearstacklabs/api/email-validator-disposable-domain-checker) | `email-validator-disposable-domain-checker.p.rapidapi.com` | `GET /v1/validate` |
| [Phone Number Validator & Carrier Lookup](https://rapidapi.com/clearstacklabs/api/phone-number-validator-carrier-lookup1) | `phone-number-validator-carrier-lookup1.p.rapidapi.com` | `GET /v1/validate` |
| **Finance** | | |
| [SEC EDGAR Company & Filings](https://rapidapi.com/clearstacklabs/api/sec-edgar-company-filings1) | `sec-edgar-company-filings1.p.rapidapi.com` | `GET /v1/company` |

Full endpoint lists, parameters, and sample responses are on [cleanpayload.com](https://cleanpayload.com).

## Sample response

`GET /v1/markdown?url=https://blog.cloudflare.com/bgp-during-rpki-outage/` on the Webpage to Markdown & Article Extractor API (Markdown shortened):

```json
{
  "url": "https://blog.cloudflare.com/bgp-during-rpki-outage/",
  "final_url": "https://blog.cloudflare.com/bgp-during-rpki-outage/",
  "cached": false,
  "title": "Observing BGP during an RPKI outage",
  "author": "Bryton Herdes, Ties de Kock",
  "published_date": "2026-12-18T16:45:08.542Z",
  "site_name": "Cloudflare Blog",
  "language": "en-us",
  "word_count": 2017,
  "char_count": 13414,
  "estimated_tokens": 3354,
  "reading_time_minutes": 9,
  "truncated": false,
  "content_container": "article",
  "markdown": "*This article, co-authored by Cloudflare Senior Principal Network Engineer Bryton Herdes and ...",
  "elapsed_ms": 310
}
```

## Errors

Errors come back as JSON with an `error` code and a `detail` message, for example:

```json
{ "error": "validation_error", "detail": "..." }
```

| Status | Meaning |
| --- | --- |
| 401 / 403 | The RapidAPI key is missing, wrong, or not subscribed to that API |
| 422 | A parameter is missing or invalid |
| 429 | Rate limit or plan quota reached; check the `Retry-After` header |

## Links

- Website: [cleanpayload.com](https://cleanpayload.com)
- Live API status: [cleanpayload.com/status](https://cleanpayload.com/status)
- Direct All-Access API (one key for all 15 APIs): [cleanpayload.com/direct-api](https://cleanpayload.com/direct-api)
- MCP server for AI agents: [CleanPayload/mcp-server](https://github.com/CleanPayload/mcp-server)
- Postman collection: [CleanPayload Developer APIs](https://www.postman.com/cleanpayload/cleanpayload-developer-apis)
- Apify Actors for bulk runs: [apify.com/cleanpayload](https://apify.com/cleanpayload)
- Contact: [contact@cleanpayload.com](mailto:contact@cleanpayload.com)

## License

[MIT](LICENSE)
