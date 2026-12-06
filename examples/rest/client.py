"""Minimal Python client for the Mirai Insights Data REST API (stdlib only)."""
import json
import os
import urllib.parse
import urllib.request

BASE = "https://mcp.mirai-insights.com/v1"


def call(tool: str, **args):
    headers = {"Accept": "application/json"}
    if os.environ.get("MIRAI_API_KEY"):
        headers["X-API-Key"] = os.environ["MIRAI_API_KEY"]
    url = f"{BASE}/tools/{tool}"
    if args:
        url += "?" + urllib.parse.urlencode({k: v for k, v in args.items() if v is not None})
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as r:
        return json.load(r)


if __name__ == "__main__":
    rates = call("sarb_key_rates")
    print("repo", rates["data"]["repo"]["value"], "prime", rates["data"]["prime"]["value"])
    print("source:", rates.get("attribution"))
