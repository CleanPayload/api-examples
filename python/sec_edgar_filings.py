#!/usr/bin/env python3
"""List recent SEC EDGAR filings for a company with the CleanPayload SEC EDGAR API.

Usage:
    export RAPIDAPI_KEY="your-rapidapi-key"
    python3 sec_edgar_filings.py [TICKER] [--form 10-K,10-Q] [--limit 10] [--json]

TICKER defaults to AAPL. Requires Python 3.8+ and no third-party packages.
Docs: https://rapidapi.com/clearstacklabs/api/sec-edgar-company-filings1
"""

import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

HOST = "sec-edgar-company-filings1.p.rapidapi.com"


def get_api_key():
    key = os.environ.get("RAPIDAPI_KEY", "").strip()
    if not key:
        sys.exit("Set the RAPIDAPI_KEY environment variable first.")
    return key


def get_filings(ticker, form, limit, api_key):
    params = {"ticker": ticker, "limit": limit}
    if form:
        params["form"] = form
    query = urllib.parse.urlencode(params)
    request = urllib.request.Request(
        f"https://{HOST}/v1/filings?{query}",
        headers={
            "X-RapidAPI-Key": api_key,
            "X-RapidAPI-Host": HOST,
            "Accept": "application/json",
        },
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.load(response)


def print_table(data):
    print(f"{data.get('name')} ({data.get('ticker')}, CIK {data.get('cik')})")
    print(f"Showing {data.get('count')} of {data.get('total_matching')} matching filings")
    print()
    print(f"{'Filed':<12}{'Form':<10}{'Period':<12}Document")
    for filing in data.get("filings") or []:
        print(
            f"{filing.get('filing_date') or '':<12}"
            f"{filing.get('form') or '':<10}"
            f"{filing.get('report_date') or '':<12}"
            f"{filing.get('filing_url') or filing.get('index_url') or ''}"
        )


def main():
    parser = argparse.ArgumentParser(description="List recent SEC EDGAR filings for a ticker.")
    parser.add_argument("ticker", nargs="?", default="AAPL", help="stock ticker (default: AAPL)")
    parser.add_argument("--form", help="form filter, e.g. 10-K or 10-K,10-Q")
    parser.add_argument("--limit", type=int, default=10, help="number of filings, 1-100 (default: 10)")
    parser.add_argument("--json", action="store_true", help="print the raw JSON response")
    args = parser.parse_args()

    api_key = get_api_key()
    try:
        result = get_filings(args.ticker.upper(), args.form, args.limit, api_key)
    except urllib.error.HTTPError as err:
        body = err.read().decode("utf-8", "replace")
        sys.exit(f"HTTP {err.code}: {body}")
    except urllib.error.URLError as err:
        sys.exit(f"Request failed: {err.reason}")

    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print_table(result)


if __name__ == "__main__":
    main()
