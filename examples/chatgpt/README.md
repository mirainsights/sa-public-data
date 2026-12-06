# ChatGPT

## As a custom connector (developer mode)

1. ChatGPT → Settings → Apps → Advanced settings → turn on **Developer mode** (available on plans that allow it).
2. **Create app**: name `Mirai Insights Data`, MCP server URL `https://mcp.mirai-insights.com/mcp`, authentication **No authentication**.
3. In a chat, pick the app from the tools menu and ask: "Which government tenders close this week?"

Custom apps send no custom headers, so this uses the free tools.

## OpenAI Responses API (remote MCP tool)

```python
from openai import OpenAI
import os

client = OpenAI()
tool = {
    "type": "mcp",
    "server_label": "mirai_insights",
    "server_url": "https://mcp.mirai-insights.com/mcp",
    "require_approval": "never",
}
if os.environ.get("MIRAI_API_KEY"):
    tool["headers"] = {"X-API-Key": os.environ["MIRAI_API_KEY"]}

resp = client.responses.create(
    model="gpt-5",
    tools=[tool],
    input="Give me Cape Town's latest audit opinion and its irregular expenditure, with sources.",
)
print(resp.output_text)
```

Check the model name against the current OpenAI docs.
