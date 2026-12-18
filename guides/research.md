# Guide to GitHub Tools for Search, Documentation, Citations & Permitted Reading

## Executive Summary & Core Operating Principles

This guide provides official documentation, configuration patterns, execution commands, tool schemas, and validation checks for recent GitHub tools and Model Context Protocol (MCP) servers dedicated to **search**, **version-grounded documentation**, **citation generation**, and **permitted reading**. 

### Key Operating Standards
1. **Permitted Reading**: All tools operate within explicit authorization boundaries (public APIs, permitted repository scopes, or user-provided access tokens). Access control lists (ACLs) and network boundaries are strictly respected.
2. **Zero Evasion**: Tools do not employ anti-bot bypasses, user-agent spoofing, or unauthorized perimeter traversal. Reading is strictly policy-compliant and observable.
3. **Grounded Citations**: Documentation and search responses preserve source URLs, commit SHAs, file paths, and line-range metadata to prevent hallucinations and enable auditability.
4. **Least-Privilege Execution**: MCP servers and browser agents operate with read-only flags enabled (`--read-only` or equivalent) to prevent unintended mutations.

---

## 1. Obscura: Headless Browser Engine & MCP for Permitted Reading

### 1.1 Overview & Architecture
[Obscura](https://github.com/h4ckf0r0day/obscura) is an open-source, Rust-based headless browser engine engineered specifically for AI agents and web scraping. Operating with a minimal memory footprint (~34MB), Obscura embeds the V8 JavaScript engine and provides a Chrome DevTools Protocol (CDP) endpoint and dedicated MCP server integration (`obscura-mcp`). It enables agents to navigate, render, and inspect permitted web pages in clean, isolated sessions.

### 1.2 Official Links
* **GitHub Repository**: [https://github.com/h4ckf0r0day/obscura](https://github.com/h4ckf0r0day/obscura)
* **Official Website**: [https://www.obscura.sh/](https://www.obscura.sh/)

### 1.3 Setup & Configuration Commands

#### Environment Variables
* `OBSCURA_PORT`: Port for the CDP endpoint (default: `9222`).
* `OBSCURA_WEB_SEARCH`: Enables or disables the web search tool module (`enabled` / `disabled`).
* `OBSCURA_ALLOW_PRIVATE_NETWORK`: Set to `false` (default) to block private IP ranges and local network access.

#### MCP Client Configuration (`mcpServers` JSON)
```json
{
  "mcpServers": {
    "obscura": {
      "command": "obscura-mcp",
      "args": [
        "--allow-private-network=false"
      ],
      "env": {
        "OBSCURA_PORT": "9222",
        "OBSCURA_WEB_SEARCH": "enabled"
      }
    }
  }
}
```

#### Pre-built Binary Execution Command
```bash
# Launch Obscura CDP headless engine on port 9222
obscura --port 9222 --headless --allow-private-network=false
```

### 1.4 Use Commands & Tool Calls

* `browser_navigate`: Navigates to a permitted URL.
  * Parameters: `{"url": "https://docs.example.com"}`
* `browser_evaluate`: Executes read-only JavaScript in the page context to extract rendered text or DOM elements.
  * Parameters: `{"script": "document.body.innerText"}`
* `browser_screenshot`: Captures visual page snapshots for layout inspection.
  * Parameters: `{"full_page": true}`
* `browser_click`: Clicks a DOM element via selector for interactive documentation navigation.
  * Parameters: `{"selector": "#docs-search-button"}`
* `browser_type`: Types search queries into page input fields.
  * Parameters: `{"selector": "input[type='search']", "text": "API authentication"}`

### 1.5 Verification & Health Checks

#### CDP Endpoint Status Check
```bash
curl -s http://localhost:9222/json/version
```

#### Expected Output
```json
{
  "Browser": "Obscura/1.0",
  "Protocol-Version": "1.3",
  "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) Obscura/1.0",
  "V8-Version": "11.x"
}
```

---

## 2. Context7: Up-to-Date Code Documentation & Citation Platform

### 2.1 Overview & Architecture
[Context7](https://github.com/upstash/context7) is an open-source documentation MCP server platform maintained by Upstash. Context7 indexes official code documentation and code examples directly from source repositories and official doc sites. It allows AI agents and coding assistants (Claude, Codex, Cursor, Copilot) to fetch real-time, version-specific documentation into context windows, preventing out-of-date API hallucinations.

### 2.2 Official Links
* **GitHub Repository**: [https://github.com/upstash/context7](https://github.com/upstash/context7)
* **Official Platform**: [https://context7.com/](https://context7.com/)

### 2.3 Setup & Configuration Commands

#### Environment Variables
* `CONTEXT7_API_KEY`: (Optional) API key for authenticated or higher rate-limit access to the Context7 index.

#### MCP Client Configuration (`mcpServers` JSON)
```json
{
  "mcpServers": {
    "context7": {
      "command": "npx",
      "args": [
        "-y",
        "@upstash/context7-mcp"
      ],
      "env": {
        "CONTEXT7_API_KEY": "<YOUR_CONTEXT7_API_KEY>"
      }
    }
  }
}
```

### 2.4 Use Commands & Tool Calls

* `resolve-library-id`: Searches the Context7 index to resolve a user query or library name into an exact Context7 library ID.
  * Parameters: `{"query": "Next.js App Router"}`
  * Sample Response: `{"libraryId": "/vercel/next.js"}`
* `get-library-docs`: Fetches targeted, version-grounded documentation and code snippets for a specific library topic.
  * Parameters: `{"libraryId": "/vercel/next.js", "query": "Server Actions authentication"}`

### 2.5 Verification & Health Checks

#### Platform API Status Verification
```bash
curl -sI https://context7.com/
```

#### Tool Resolution Verification Check
Call `resolve-library-id` with a standard library keyword (e.g. `react` or `next.js`) and confirm that a valid `libraryId` and documentation snippet list are returned with complete source attributions.

---

## 3. Grounded Docs MCP Server (`docs-mcp-server`)

### 3.1 Overview & Architecture
[Grounded Docs MCP Server](https://github.com/arabold/docs-mcp-server) is an open-source MCP server developed by Arabold that acts as a local or self-hosted alternative to third-party documentation services. It crawls, indexes, and vector-searches documentation from websites, GitHub repositories, Markdown files, PDFs, and Jupyter notebooks. It grounds AI assistant responses with explicit file and URL citations.

### 3.2 Official Links
* **GitHub Repository**: [https://github.com/arabold/docs-mcp-server](https://github.com/arabold/docs-mcp-server)

### 3.3 Setup & Configuration Commands

#### Environment Variables
* `OPENAI_API_KEY`: Required for embedding model generation when vector search is enabled.
* `DOCS_MCP_VECTOR_SEARCH`: Set to `true` to enable semantic vector index matching.
* `DOCS_MCP_SCOPE`: Defines URL crawling scope (`hostname` or `domain`).

#### MCP Client Configuration (`mcpServers` JSON)
```json
{
  "mcpServers": {
    "docs-mcp": {
      "command": "npx",
      "args": [
        "-y",
        "docs-mcp-server"
      ],
      "env": {
        "OPENAI_API_KEY": "<YOUR_OPENAI_API_KEY>",
        "DOCS_MCP_VECTOR_SEARCH": "true"
      }
    }
  }
}
```

### 3.4 Use Commands & Tool Calls

* `search_docs`: Performs semantic and keyword search across indexed documentation sources, returning matching passages along with direct citation links.
  * Parameters: `{"query": "middleware authentication pipeline"}`
* `get_documentation`: Retrieves full document sections or specific topic pages from the local vector index.
  * Parameters: `{"topic": "configuration"}`
* `fetch_url`: Downloads and parses a single documentation page into clean Markdown, preserving original page headings and anchor links.
  * Parameters: `{"url": "https://docs.example.com/api/v1"}`

### 3.5 Verification & Health Checks

#### Index Scope & Configuration Audit
Verify server initialization logs to ensure scope rules and API keys are recognized without error:
```bash
npx -y docs-mcp-server --check-config
```

#### Search Query Citation Check
Execute `search_docs` through your MCP client and verify that each returned text snippet includes a corresponding `source_url` or `file_path` field.

---

## 4. Official GitHub MCP Server (`github-mcp-server`)

### 4.1 Overview & Architecture
The [GitHub MCP Server](https://github.com/github/github-mcp-server) is the official Model Context Protocol server provided and maintained by GitHub. It connects AI tools directly to GitHub's REST and GraphQL APIs, enabling agents to search code across permitted repositories, retrieve file contents with exact line citations, inspect pull requests and issues, and manage repository assets within permitted access scopes.

### 4.2 Official Links
* **GitHub Repository**: [https://github.com/github/github-mcp-server](https://github.com/github/github-mcp-server)
* **Official GitHub Documentation Guide**: [https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/copilot-for-common-tasks/use-the-github-mcp-server](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/copilot-for-common-tasks/use-the-github-mcp-server)

### 4.3 Setup & Configuration Commands

#### Environment Variables
* `GITHUB_PERSONAL_ACCESS_TOKEN`: GitHub Personal Access Token (PAT) with fine-grained or classic scopes (`repo`, `read:org`, `read:user`).
* `GITHUB_READ_ONLY`: Set to `true` or pass `--read-only` flag to enforce strict read-only operation.

#### MCP Client Configuration (`mcpServers` JSON)

##### Stdio / NPX Configuration
```json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-github",
        "--read-only"
      ],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "<YOUR_GITHUB_PAT>"
      }
    }
  }
}
```

##### Container Isolation Configuration (Docker)
```json
{
  "mcpServers": {
    "github": {
      "command": "docker",
      "args": [
        "run",
        "-i",
        "--rm",
        "-e",
        "GITHUB_PERSONAL_ACCESS_TOKEN",
        "ghcr.io/github/github-mcp-server:latest",
        "--read-only"
      ],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "<YOUR_GITHUB_PAT>"
      }
    }
  }
}
```

### 4.4 Use Commands & Tool Calls

* `search_code`: Searches code across accessible repositories, supporting qualify filters (`repo:owner/name`, `path:src/`, `extension:ts`).
  * Parameters: `{"q": "repo:owner/repo_name function_name"}`
* `search_repositories`: Queries public and permitted private repositories by name, topic, or description.
  * Parameters: `{"q": "user:owner topic:mcp"}`
* `get_file_contents`: Reads file contents from a repository at a specific branch, tag, or commit SHA, returning raw content and line metadata.
  * Parameters: `{"owner": "owner_name", "repo": "repo_name", "path": "src/index.ts", "ref": "main"}`

### 4.5 Verification & Health Checks

#### Authentication Status Check
```bash
gh auth status
```

#### API Rate Limit & Token Scope Check
```bash
curl -s -H "Authorization: Bearer $GITHUB_PERSONAL_ACCESS_TOKEN" https://api.github.com/rate_limit
```

#### Expected Rate Limit Response
```json
{
  "resources": {
    "core": {
      "limit": 5000,
      "remaining": 4995,
      "reset": 1700000000
    },
    "search": {
      "limit": 30,
      "remaining": 30,
      "reset": 1700000000
    }
  }
}
```

---

## 5. Tool Capabilities Matrix

| Tool | Focus Area | Official Repo / Link | Setup Runtime | Key Capabilities | Citation Format |
|---|---|---|---|---|---|
| **Obscura** | Headless Browser Navigation & Permitted Web Reading | [h4ckf0r0day/obscura](https://github.com/h4ckf0r0day/obscura) | Binary / Cargo / MCP | CDP endpoint, V8 execution, isolated sessions, DOM traversal | URL & DOM selector references |
| **Context7** | Real-Time Version-Grounded Library Docs | [upstash/context7](https://github.com/upstash/context7) | NPX `@upstash/context7-mcp` | Real-time docs lookup, version-specific API search | Library ID & direct page links |
| **Docs MCP** | Local & Custom Vector Documentation Search | [arabold/docs-mcp-server](https://github.com/arabold/docs-mcp-server) | NPX `docs-mcp-server` | Vector indexing, Markdown/PDF parsing, local docs search | Source URL & local file path |
| **GitHub MCP** | Official GitHub API Integration & Code Search | [github/github-mcp-server](https://github.com/github/github-mcp-server) | Docker / NPX `@modelcontextprotocol/server-github` | Permitted code search, file reading, issue/PR management | Commit SHA, file path, line numbers |
