# mcp_docfetcher

Minimal MCP server that exposes a single tool to fetch raw text from any URL via HTTP GET.

## Installation

```
pip install -r requirements.txt
```

## Start

```
python server.py
```

## Tool example

```
Tool: fetch_docs
Input: { "url": "https://example.com" }
Output: <raw response text>

Tool: search_docs
Input: { "query": "oauth guide", "site": "developer.example.com" }
Output: <top result URLs, one per line>
```

## VS Code Copilot integration

Add this to your VS Code settings:

```
"copilot.mcpServers": {
  "doc-fetcher": {
    "command": "python3",
    "args": ["<pfad>/server.py"]
  }
}
```
