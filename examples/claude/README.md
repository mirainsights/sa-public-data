# Claude

## claude.ai (web, desktop and mobile apps)

1. Settings → Connectors → **Add custom connector**.
2. Name: `Mirai Insights Data`. URL: `https://mcp.mirai-insights.com/mcp`.
3. Leave authentication empty. The free tools work straight away.
4. In a chat, enable the connector from the tools menu and ask: "Which municipalities in the Western Cape got clean audits?"

Custom connectors on claude.ai send no custom headers, so use the free tools there, or the API-key setup below in Claude Code or the API.

## Claude Code

```bash
# free tools
claude mcp add --transport http mirai-insights https://mcp.mirai-insights.com/mcp

# with an API key for priced tools
claude mcp add --transport http mirai-insights https://mcp.mirai-insights.com/mcp \
  --header "X-API-Key: $MIRAI_API_KEY"
```

## Claude API (MCP connector)

```python
import anthropic, os

client = anthropic.Anthropic()
resp = client.beta.messages.create(
    model="claude-sonnet-4-5",
    max_tokens=1500,
    betas=["mcp-client-2025-11-20"],
    mcp_servers=[{
        "type": "url",
        "url": "https://mcp.mirai-insights.com/mcp",
        "name": "mirai-insights",
        # priced tools: set MIRAI_API_KEY; the API forwards it as a bearer token,
        # which the server accepts as well as X-API-Key
        **({"authorization_token": os.environ["MIRAI_API_KEY"]} if os.environ.get("MIRAI_API_KEY") else {}),
    }],
    tools=[{"type": "mcp_toolset", "mcp_server_name": "mirai-insights"}],
    messages=[{"role": "user", "content": "What are the repo and prime rates today, and when did repo last change?"}],
)
print(resp.content[-1].text)
```

Check the beta header and model name against the current Claude API docs before you ship this.
