# Installing Mirai Insights Data (for AI coding agents)

This is a hosted remote MCP server. Do not clone, build or run anything.

1. Add a remote MCP server named `mirai-insights` with transport Streamable HTTP and URL `https://mcp.mirai-insights.com/mcp`.
   - Cline: `cline mcp install mirai-insights --transport http https://mcp.mirai-insights.com/mcp`
   - Or edit the MCP settings JSON:
     ```json
     { "mcpServers": { "mirai-insights": { "type": "streamableHttp", "url": "https://mcp.mirai-insights.com/mcp" } } }
     ```
2. No API key is needed for the free tools. If the user has a Mirai API key, add the header `X-API-Key: <key>` so priced tools work. Ask the user for the key; never invent one. A key comes from https://data.mirai-insights.com/get-started.html.
3. Check the install by calling `sarb_key_rates` (no arguments). It should return the current repo and prime rates with an `attribution` block.
4. When you use a result, cite the source named in its `attribution` block.
