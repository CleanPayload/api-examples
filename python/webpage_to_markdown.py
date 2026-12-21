#!/usr/bin/env python3
"""Convert a web page to clean Markdown with the CleanPayload Webpage to Markdown API.

Usage:
    export RAPIDAPI_KEY="your-rapidapi-key"
    python3 webpage_to_markdown.py [URL]

Requires Python 3.8+ and no third-party packages.
Docs: https://rapidapi.com/clearstacklabs/api/webpage-to-markdown-article-extractor
"""

import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

HOST = "webpage-to-markdown-article-extractor.p.rapidapi.com"
DEFAULT_URL = "https://example.com"


def get_api_key():
    key = os.environ.get("RAPIDAPI_KEY", "").strip()
    if not key:
        sys.exit("Set the RAPIDAPI_KEY environment variable first.")
    return key


def fetch_markdown(url, api_key):
    query = urllib.parse.urlencode({
        "url": url,
        "include_links": "true",
        "include_images": "false",
    })
    request = urllib.request.Request(
        f"https://{HOST}/v1/markdown?{query}",
        headers={
            "X-RapidAPI-Key": api_key,
            "X-RapidAPI-Host": HOST,
            "Accept": "application/json",
        },
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.load(response)


def main():
    url = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_URL
    api_key = get_api_key()
    try:
        result = fetch_markdown(url, api_key)
    except urllib.error.HTTPError as err:
        body = err.read().decode("utf-8", "replace")
        sys.exit(f"HTTP {err.code}: {body}")
    except urllib.error.URLError as err:
        sys.exit(f"Request failed: {err.reason}")
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
