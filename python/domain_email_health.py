#!/usr/bin/env python3
"""Audit a domain's email authentication records with the CleanPayload Domain & Email Health API.

Calls GET /v1/email-auth, which reports MX records, the mail provider, SPF, DMARC,
BIMI, and a 0-100 email security score.

Note on DKIM: DKIM keys are published under a selector chosen by the mail sender
(<selector>._domainkey.<domain>), so they can't be checked without knowing the
selector. This endpoint reports the DMARC DKIM alignment mode (adkim) instead.

Usage:
    export RAPIDAPI_KEY="your-rapidapi-key"
    python3 domain_email_health.py [DOMAIN] [--json]

Requires Python 3.8+ and no third-party packages.
Docs: https://rapidapi.com/clearstacklabs/api/domain-email-health1
"""

import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

HOST = "domain-email-health1.p.rapidapi.com"
DEFAULT_DOMAIN = "github.com"


def get_api_key():
    key = os.environ.get("RAPIDAPI_KEY", "").strip()
    if not key:
        sys.exit("Set the RAPIDAPI_KEY environment variable first.")
    return key


def check_email_auth(domain, api_key):
    query = urllib.parse.urlencode({"domain": domain})
    request = urllib.request.Request(
        f"https://{HOST}/v1/email-auth?{query}",
        headers={
            "X-RapidAPI-Key": api_key,
            "X-RapidAPI-Host": HOST,
            "Accept": "application/json",
        },
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.load(response)


def yes_no(value):
    return "yes" if value else "no"


def print_summary(data):
    spf = data.get("spf") or {}
    dmarc = data.get("dmarc") or {}
    bimi = data.get("bimi") or {}

    print(f"Domain:               {data.get('domain')}")
    print(f"Email security score: {data.get('email_security_score')}/100")
    print()
    print(f"MX records:           {yes_no(data.get('has_mx'))}")
    for mx in data.get("mx_records") or []:
        print(f"  {mx.get('priority'):>3}  {mx.get('host')}")
    if data.get("email_provider"):
        print(f"Mail provider:        {data['email_provider']}")
    print()
    print(f"SPF:                  {yes_no(spf.get('present'))}")
    if spf.get("present"):
        print(f"  policy:             {spf.get('policy')}")
        print(f"  DNS lookups:        {spf.get('dns_lookup_count')} (limit is 10)")
    print(f"DMARC:                {yes_no(dmarc.get('present'))}")
    if dmarc.get("present"):
        print(f"  policy:             {dmarc.get('policy')}")
        print(f"  DKIM alignment:     {dmarc.get('adkim')}")
        print(f"  SPF alignment:      {dmarc.get('aspf')}")
        print(f"  reports to:         {dmarc.get('rua') or 'none'}")
    print(f"BIMI:                 {yes_no(bimi.get('present'))}")

    issues = data.get("issues") or []
    if issues:
        print()
        print("Issues:")
        for issue in issues:
            print(f"  - {issue}")


def main():
    args = [a for a in sys.argv[1:] if a != "--json"]
    as_json = "--json" in sys.argv[1:]
    domain = args[0] if args else DEFAULT_DOMAIN
    api_key = get_api_key()
    try:
        result = check_email_auth(domain, api_key)
    except urllib.error.HTTPError as err:
        body = err.read().decode("utf-8", "replace")
        sys.exit(f"HTTP {err.code}: {body}")
    except urllib.error.URLError as err:
        sys.exit(f"Request failed: {err.reason}")

    if as_json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print_summary(result)


if __name__ == "__main__":
    main()
