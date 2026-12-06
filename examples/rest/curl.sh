#!/usr/bin/env bash
# Mirai Insights Data REST examples. Free calls need no key.
BASE=https://mcp.mirai-insights.com

curl -s "$BASE/v1/tools" | head -c 400; echo                             # list tools with prices
curl -s "$BASE/v1/tools/sarb_key_rates"; echo                            # repo, prime, CPI, USD/ZAR
curl -s "$BASE/v1/tools/muni_find?query=Cape%20Town"; echo               # find a municipality
curl -s "$BASE/v1/tools/muni_audit_outcomes?municipality=CPT"; echo      # audit opinions
curl -s "$BASE/v1/tools/tenders_closing_soon?days=7&limit=10"; echo      # tenders closing this week

# Priced (R1-R5 per call): needs a key from https://data.mirai-insights.com/get-started.html
if [ -n "$MIRAI_API_KEY" ]; then
  curl -s -H "X-API-Key: $MIRAI_API_KEY" "$BASE/v1/tools/sarb_rate_changes?series=repo&since=2023-01-01"; echo
  curl -s -H "X-API-Key: $MIRAI_API_KEY" "$BASE/v1/billing/balance"; echo
fi
