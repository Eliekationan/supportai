from langchain_mcp_adapters.client import MultiServerMCPClient

async def get_tools():

    client = MultiServerMCPClient(
        {
            "laravel": {
                "url": "http://127.0.0.1:8081/api/mcp",
                "transport": "streamable_http",
                "headers": {
                    "Authorization": "Bearer VOTRE_TOKEN_SANCTUM",
                },
            }
        }
    )

    return await client.get_tools()