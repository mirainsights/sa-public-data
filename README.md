# Mirai Insights Data: South African public data for AI agents

South African public-sector data, cleaned up and cited, for Claude, ChatGPT, Cursor, n8n, LangChain or your own agent.

- **Municipal finance and audits** (National Treasury Municipal Money): audit opinions, irregular and wasteful expenditure, balance sheets for all 257 municipalities.
- **Government tenders and contract awards** (National Treasury eTenders OCDS): search tenders, see what closes this week, scan awards by buyer, supplier and value.
- **Rates, inflation and FX** (South African Reserve Bank): repo, prime, JIBAR, ZARONIA, CPI, bond yields and rand exchange rates, with history.

Every result is JSON with an `attribution` block (publisher, licence, source URL, retrieval time) so the agent can cite it.

| | |
|---|---|
| MCP server (Streamable HTTP) | `https://mcp.mirai-insights.com/mcp` |
| Official MCP Registry name | `com.mirainsights/sa-public-data` |
| REST / OpenAPI | `https://mcp.mirai-insights.com/openapi.json` |
| Website | https://data.mirai-insights.com |
| Get an API key | https://data.mirai-insights.com/get-started.html |
| For LLMs | https://data.mirai-insights.com/llms.txt |

This repository holds connection examples only. The server is hosted; there is nothing to install or run.

## Quick start

No sign-up is needed for the free tools. Add the server URL to your client:

```json
{
  "mcpServers": {
    "mirai-insights": {
      "type": "http",
      "url": "https://mcp.mirai-insights.com/mcp"
    }
  }
}
```

Then ask: *"Did Cape Town get a clean audit last year?"*, *"Which government tenders close this week?"* or *"What are the repo and prime rates today?"*

For priced tools, add your key as a header: `"headers": { "X-API-Key": "YOUR_KEY" }`. Send a real key or none at all: an invalid key is rejected (HTTP 401) even on free tools.

Or call REST directly:

```bash
curl "https://mcp.mirai-insights.com/v1/tools/sarb_key_rates"
curl "https://mcp.mirai-insights.com/v1/tools/muni_audit_outcomes?municipality=CPT"
```

## Examples

| Client | Folder |
|---|---|
| Claude (claude.ai, Claude Desktop, Claude Code) | [examples/claude](examples/claude) |
| ChatGPT | [examples/chatgpt](examples/chatgpt) |
| Cursor | [examples/cursor](examples/cursor) |
| VS Code (GitHub Copilot) | [examples/vscode](examples/vscode) |
| n8n | [examples/n8n](examples/n8n) |
| LangChain / LangGraph (Python) | [examples/langchain](examples/langchain) |
| Plain REST (curl, Python) | [examples/rest](examples/rest) |
| Cline (agent install guide) | [llms-install.md](llms-install.md) |

## Tools

| Group | Tool | Price per call |
|---|---|---|
| Municipal | `muni_find` | free |
| Municipal | `muni_audit_outcomes` | free |
| Municipal | `muni_uifw_expenditure` | free for the latest year; R1 for more years |
| Municipal | `muni_financial_position` | free |
| Municipal | `muni_data_coverage` | free |
| eTenders | `tenders_search` | free for windows up to 7 days; R1 wider |
| eTenders | `tenders_closing_soon` | free |
| eTenders | `tenders_get_release` | free |
| eTenders | `awards_search` | R2 |
| SARB | `sarb_key_rates` | free |
| SARB | `sarb_market_rates` | free |
| SARB | `sarb_exchange_rates` | free |
| SARB | `sarb_series_history` | R1 |
| SARB | `sarb_rate_changes` | R1 |
| Joined | `joined_municipality_profile` | R5 |
| Platform | `briefs_list` | free |
| Platform | `brief_get` | free |
| Platform | `snapshot_history` | R1 |

Priced tools draw from a prepaid rand wallet tied to your API key, topped up through PayFast. Machine-readable prices: https://data.mirai-insights.com/pricing.json. Pay-per-call with x402 (USDC) is coming soon.

## Sources and attribution

| Source | Terms |
|---|---|
| National Treasury Municipal Money | Terms of Use: commercial reuse with acknowledgement of National Treasury and the publication date |
| National Treasury eTenders OCDS | PDDL 1.0; keep the link to the original release |
| South African Reserve Bank | Reproduction with full acknowledgement of the SARB as the source |

Officials' contact details are removed from procurement records. Data is reported by public bodies and can lag by months. Not affiliated with or endorsed by National Treasury or the South African Reserve Bank. Results are information, not financial, legal or procurement advice.

## Support

info@mirai-insights.com · Mirai Insights (Pty) Ltd, Cape Town, South Africa

[![Mirai Insights: SA Public Data MCP connector](https://glama.ai/mcp/connectors/com.mirainsights/sa-public-data/badges/score.svg)](https://glama.ai/mcp/connectors/com.mirainsights/sa-public-data)

Licence: the example code in this repository is MIT licensed. The data returned by the service is subject to the source terms above and the service terms at https://data.mirai-insights.com/legal/terms.html.
