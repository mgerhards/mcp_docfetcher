import requests
from mcp import Server, Tool, fields


server = Server(name="doc-fetcher", version="1.0.0")


@server.tool(
    Tool(
        name="fetch_docs",
        description="Fetch raw text from a URL",
        inputSchema=fields.Object(
            properties={
                "url": fields.String(description="URL to fetch"),
            },
            required=["url"],
        ),
        outputSchema=fields.String(description="Raw response text"),
    )
)
def fetch_docs(url: str) -> str:
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.text
    except Exception as exc:
        return f"Error: {exc}"


@server.tool(
    Tool(
        name="search_docs",
        description="Search a site on Google for a query string",
        inputSchema=fields.Object(
            properties={
                "query": fields.String(description="Search query"),
                "site": fields.String(description="Site to search, e.g. example.com"),
            },
            required=["query", "site"],
        ),
        outputSchema=fields.String(description="Top result URLs, one per line"),
    )
)
def search_docs(query: str, site: str) -> str:
    try:
        params = {"q": f"site:{site} {query}"}
        headers = {"User-Agent": "mcp-docfetcher"}
        response = requests.get(
            "https://www.google.com/search", params=params, headers=headers, timeout=10
        )
        response.raise_for_status()
        matches = []
        parts = response.text.split("/url?q=")
        for part in parts[1:]:
            link = part.split("&", 1)[0]
            if link.startswith("http"):
                matches.append(link)
            if len(matches) >= 5:
                break
        if not matches:
            return "No results found."
        return "\n".join(matches)
    except Exception as exc:
        return f"Error: {exc}"


if __name__ == "__main__":
    server.run()
