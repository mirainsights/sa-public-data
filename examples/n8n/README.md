# n8n

`weekly-tenders-digest.json` is a ready workflow: every Monday at 07:00 it pulls tenders closing in the next 7 days and the current SARB key rates, and formats a digest you can send on with any n8n node (email, Slack, Telegram).

Import: n8n → Workflows → **Import from file**. It uses only free tools, so no key is needed. For priced tools, add a header `X-API-Key` to the HTTP Request nodes (use an n8n credential of type Header Auth).

Using an AI Agent node instead? Add an **MCP Client Tool** sub-node with endpoint `https://mcp.mirai-insights.com/mcp`, transport HTTP Streamable, and (for priced tools) Header Auth with `X-API-Key`.
