# Comprehensive Guide: GitHub Development, Testing, Defensive Quality & Cloudflare Audit Tools (including MCPs)

## Executive Summary & Scope

This guide provides source-backed installation, configuration, execution, permission, and verification protocols for popular **GitHub Development**, **Automated Testing**, **Defensive Quality / Security**, and **Cloudflare Security & Audit** tools, including native **Model Context Protocol (MCP)** servers and AI security skills.

All configurations enforce **defensive least-privilege access**, **read-only modes**, and **sandbox isolation** to prevent unauthorized state modifications, secret exposure, or prompt injection risks during automated agent execution.

---

## 1. GitHub Development Tools & MCPs

### 1.1 GitHub MCP Server (`github/github-mcp-server`)

* **Primary Repository**: [github/github-mcp-server](https://github.com/github/github-mcp-server)
* **Official Documentation**: [GitHub Copilot & Agent MCP Support](https://docs.github.com/en/copilot/concepts/customizations/mcp)
* **Container Registry & NPM**: `ghcr.io/github/github-mcp-server`, `@modelcontextprotocol/server-github`

#### Installation & Setup Commands
```bash
# Option A: Docker Execution in Read-Only Mode (Recommended for Agent Isolation)
docker run -i --rm \
  -e GITHUB_PERSONAL_ACCESS_TOKEN=$GITHUB_PERSONAL_ACCESS_TOKEN \
  -e GITHUB_READ_ONLY=yes \
  ghcr.io/github/github-mcp-server:latest --read-only

# Option B: Claude Code CLI / Stdio Integration
claude mcp add github \
  --env GITHUB_PERSONAL_ACCESS_TOKEN=$GITHUB_PERSONAL_ACCESS_TOKEN \
  --transport stdio \
  -- npx -y @modelcontextprotocol/server-github --read-only
```

#### MCP Client Configuration (`mcpServers` JSON)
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
        "GITHUB_PERSONAL_ACCESS_TOKEN": "<REDACTED>"
      }
    }
  }
}
```

#### Permissions & Security Scopes
* **Classic Personal Access Token (PAT)**: `repo` (or `public_repo`), `read:org`, `read:user`.
* **Fine-Grained PAT (Least Privilege)**:
  * `Repository permissions` -> `Contents: Read-only`
  * `Repository permissions` -> `Issues: Read-only`
  * `Repository permissions` -> `Pull requests: Read-only`
  * `Repository permissions` -> `Metadata: Read-only`
* **Read-Only Enforcement**: Passing `--read-only`, `GITHUB_READ_ONLY=yes`, or `X-MCP-Readonly: true` header explicitly disables mutating tools (`create_issue`, `create_pull_request`, `push_files`, `fork_repository`).

#### Usage Commands & JSON-RPC Test Tool Calls
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "search_repositories",
    "arguments": {
      "query": "intent-forge",
      "per_page": 3
    }
  }
}
```

#### Verification & Health Checks
```bash
# Verify Docker image pull and read-only response
docker run --rm ghcr.io/github/github-mcp-server:latest --version

# Verify read-only restriction by checking disabled state on mutating actions
# Expected result: Error response stating tool is disabled in read-only mode.
```

---

### 1.2 GitHub CLI (`gh`)

* **Primary Repository**: [cli/cli](https://github.com/cli/cli)
* **Official Documentation**: [cli.github.com](https://cli.github.com)

#### Installation & Setup Commands
```bash
# macOS via Homebrew
brew install gh

# Debian / Ubuntu Linux via official APT repository
type -p curl >/dev/null || (sudo apt update && sudo apt install curl -y)
curl -fsSL https://cli.github.com/packages/githubcli-archive-keyring.gpg | sudo dd of=/usr/share/keyrings/githubcli-archive-keyring.gpg
sudo chmod go+r /usr/share/keyrings/githubcli-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null
sudo apt update && sudo apt install gh -y

# Authentication login with read-only scopes
gh auth login --with-token < token.txt
```

#### Permissions & Scopes
* Default scopes: `repo`, `read:org`, `gist`.
* Read-only authentication: `gh auth login --scopes repo:status,read:org,read:user`.

#### Usage Commands
```bash
# Inspect repository details
gh repo view owner/repo --json name,description,stargazerCount,updatedAt

# List active issues with JSON output format
gh issue list --repo owner/repo --state open --limit 10 --json number,title,author,labels

# List open pull requests
gh pr list --repo owner/repo --state open

# Inspect workflow run status
gh run list --repo owner/repo --limit 5
```

#### Verification & Health Checks
```bash
# Verify authentication status and active token scopes
gh auth status

# Test API connectivity and user metadata retrieval
gh api user --jq '.login, .created_at'
```

---

### 1.3 GitHub CodeQL CLI & Automated Security Scanning

* **Primary Repository**: [github/codeql-action](https://github.com/github/codeql-action)
* **Documentation**: [CodeQL CLI Documentation](https://docs.github.com/en/code-security/codeql-cli)

#### Installation & Setup Commands
```bash
# Download official CodeQL CLI binary bundle
curl -L -o codeql-bundle.tar.gz https://github.com/github/codeql-action/releases/latest/download/codeql-bundle-linux64.tar.gz
tar -xvzf codeql-bundle.tar.gz -C $HOME/
export PATH="$HOME/codeql:$PATH"

# Alternative: Install CodeQL GitHub CLI extension
gh extension install github/gh-codeql
```

#### Permissions & Actions Configuration
* **GitHub Actions Workflow Permissions**:
  ```yaml
  permissions:
    security-events: write
    contents: read
    actions: read
  ```

#### Usage Commands
```bash
# Create local CodeQL database for analysis
codeql database create ./codeql-db --language=python --source-root=.

# Run security analysis using standard query packs
codeql database analyze ./codeql-db \
  python-security-and-quality.qls \
  --format=sarif-latest \
  --output=codeql-results.sarif

# Evaluate SARIF findings summary
codeql bqrs decode ./codeql-db/results/codeql/python-queries/Security/CWE-079.bqrs --format=csv
```

#### Verification & Health Checks
```bash
# Verify CodeQL installation and available extractors
codeql --version
codeql resolve extractors
codeql resolve queries
```

---

## 2. Automated Testing Tools & MCPs

### 2.1 Playwright & Playwright MCP Server (`@playwright/mcp`)

* **Primary Repository**: [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp)
* **Documentation**: [Playwright Testing Documentation](https://playwright.dev)

#### Installation & Setup Commands
```bash
# Install local Playwright testing framework
npm install -D @playwright/test
npx playwright install --with-deps chromium

# Run Playwright MCP Server in Isolated Mode via stdio
npx -y @playwright/mcp@latest --isolated
```

#### MCP Client Configuration (`mcpServers` JSON)
```json
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": ["-y", "@playwright/mcp@latest", "--isolated"]
    }
  }
}
```

#### Permissions & Isolation Requirements
* **Runtime Requirement**: Node.js 20.0.0 or higher.
* **Security Execution Profile**: Must pass `--isolated` flag to prevent state persistence across browser sessions, block local storage leakage, and enforce clean browser contexts for every invocation.
* **Network Boundary**: Restrict browser navigation targets to permitted staging/test domains or local loopback servers (`http://127.0.0.1:*`).

#### Usage Commands & MCP Tool Calls
```bash
# Run local headless Playwright test suite
npx playwright test --reporter=html
```

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "browser_navigate",
    "arguments": {
      "url": "http://127.0.0.1:3000"
    }
  }
}
```

#### Verification & Health Checks
```bash
# Check Playwright framework version
npx playwright --version

# Verify MCP server CLI flags and isolated execution mode
npx -y @playwright/mcp@latest --help
```

---

### 2.2 Vitest (Modern JavaScript/TypeScript Test Runner)

* **Primary Repository**: [vitest-dev/vitest](https://github.com/vitest-dev/vitest)
* **Documentation**: [vitest.dev](https://vitest.dev)

#### Installation & Setup Commands
```bash
# Install Vitest and coverage provider
npm install -D vitest @vitest/coverage-v8
```

#### Usage Commands
```bash
# Run full test suite once (CI mode)
npx vitest run

# Run tests with code coverage report
npx vitest run --coverage --reporter=json --reporter=default

# Run specific test file pattern
npx vitest run src/utils/auth.test.ts
```

#### Verification & Health Checks
```bash
# Verify Vitest installation
npx vitest --version

# Run dry run to check test discovery without execution
npx vitest --passWithNoTests
```

---

### 2.3 Pytest (Python Test Suite & Quality Engine)

* **Primary Repository**: [pytest-dev/pytest](https://github.com/pytest-dev/pytest)
* **Documentation**: [docs.pytest.org](https://docs.pytest.org)

#### Installation & Setup Commands
```bash
# Install Pytest with coverage and parallel execution plugins
pip install pytest pytest-cov pytest-xdist
```

#### Usage Commands
```bash
# Run full test suite with coverage report
pytest -v --cov=src --cov-report=term-missing --cov-report=json:coverage.json

# Run unit tests only, excluding integration tests
pytest -m "not integration" -n auto
```

#### Verification & Health Checks
```bash
# Verify Pytest CLI installation
pytest --version

# Collect test suite without executing tests
pytest --collect-only
```

---

## 3. Defensive Quality & SAST Security Tools & MCPs

### 3.1 Semgrep (Static Application Security Testing)

* **Primary Repository**: [semgrep/semgrep](https://github.com/semgrep/semgrep)
* **Documentation**: [semgrep.dev/docs](https://semgrep.dev/docs)

#### Installation & Setup Commands
```bash
# Install via PyPI
pip install semgrep

# macOS via Homebrew
brew install semgrep

# Docker execution (Offline Scan)
docker run --rm -v "$(pwd):/src" semgrep/semgrep semgrep scan --config=auto
```

#### Permissions & Execution Rules
* Requires **read-only local filesystem access** to repository code.
* No network connectivity or external token required when using local or offline security rulesets (`--config=p/ci` or `--config=p/security-audit`).

#### Usage Commands
```bash
# Perform security scan using community security ruleset
semgrep scan --config=p/security-audit --config=p/owasp-top-10

# Output findings in SARIF format for CI integration
semgrep scan --config=auto --sarif --output=semgrep-results.sarif
```

#### Verification & Health Checks
```bash
# Verify Semgrep version
semgrep --version

# Validate custom rule syntax
semgrep scan --validate --config=.semgrep/rules.yaml
```

---

### 3.2 Trivy (Vulnerability & Misconfiguration Scanner)

* **Primary Repository**: [aquasecurity/trivy](https://github.com/aquasecurity/trivy)
* **Documentation**: [aquasecurity.github.io/trivy](https://aquasecurity.github.io/trivy)

#### Installation & Setup Commands
```bash
# macOS via Homebrew
brew install trivy

# Debian / Ubuntu Linux
sudo apt-get install wget apt-transport-https gnupg lsb-release -y
wget -qO - https://aquasecurity.github.io/trivy-repo/deb/public.key | gpg --dearmor | sudo tee /usr/share/keyrings/trivy.gpg > /dev/null
echo "deb [signed-by=/usr/share/keyrings/trivy.gpg] https://aquasecurity.github.io/trivy-repo/deb $(lsb_release -sc) main" | sudo tee /etc/apt/sources.list.d/trivy.list
sudo apt-get update && sudo apt-get install trivy -y
```

#### Permissions & Scopes
* Read access to repository filesystem, infrastructure-as-code (IaC) files, and lockfiles.
* Docker socket read access (`/var/run/docker.sock`) required only when scanning container images.

#### Usage Commands
```bash
# Scan repository filesystem for vulnerable dependencies and IaC misconfigurations
trivy fs . --severity HIGH,CRITICAL --format json -o trivy-results.json

# Scan container image for OS and application vulnerabilities
trivy image myapp:latest --severity CRITICAL

# Fail build on CRITICAL vulnerabilities
trivy fs --exit-code 1 --severity CRITICAL .
```

#### Verification & Health Checks
```bash
# Verify Trivy version and vulnerability database update status
trivy --version
```

---

### 3.3 Ruff & ESLint (Defensive Code Quality & Linter Engines)

* **Primary Repositories**: [astral-sh/ruff](https://github.com/astral-sh/ruff), [eslint/eslint](https://github.com/eslint/eslint)

#### Installation & Setup Commands
```bash
# Install Ruff for Python
pip install ruff

# Install ESLint & TypeScript parser for JavaScript/TypeScript
npm install -D eslint @typescript-eslint/parser @typescript-eslint/eslint-plugin
```

#### Usage Commands
```bash
# Run Ruff linting with security rules (S flag)
ruff check . --select S,E,F,B --output-format=full

# Check formatting without modifying files
ruff format --check .

# Run ESLint across TypeScript codebase
npx eslint . --ext .ts,.tsx --max-warnings=0
```

#### Verification & Health Checks
```bash
# Check tool versions
ruff --version
npx eslint --version
```

---

## 4. Cloudflare Audit Tools & MCPs

### 4.1 Cloudflare Security Audit Skill (`cloudflare/security-audit-skill`)

* **Primary Repository**: [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill)
* **Official Announcement**: [Cloudflare Blog - Security Audit Skill](https://blog.cloudflare.com/new-security-audit-skill/)
* **Vulnerability Harness Reference**: [Cloudflare Blog - Build Your Own Harness](https://blog.cloudflare.com/build-your-own-vulnerability-harness/)

#### Overview & Execution Methodology
The Cloudflare Security Audit Skill transforms AI coding agents into autonomous security reviewers using a 5-phase structured methodology:
1. **Reconnaissance**: Maps entry points, authentication boundaries, and data ingestion paths.
2. **Unit Review**: Audits individual code modules against OWASP and attack class vectors.
3. **Coverage-Led Hunting**: Traces data flow across file boundaries to uncover complex architectural logic bugs.
4. **Verification & Validation**: Executes machine-readable test harnesses to dynamically verify findings and filter out false positives.
5. **Structured Reporting**: Outputs verified vulnerabilities in standardized SARIF and Markdown formats.

#### Sandbox & Isolation Requirements
* **Mandatory Container Isolation**: Running agent security audits on untrusted repositories carries risks of indirect prompt injection and malicious script execution. Scans must be executed inside disposable, ephemeral Docker containers.
* **Sandbox Security Execution Profile**:
  * Root filesystem mounted as `--read-only`.
  * Egress network traffic blocked (`--network=none`) or restricted strictly to necessary APIs.
  * Disposable mount for output reports (`-v $(pwd)/audit-results:/output`).

#### Setup & Execution Workflow
```bash
# Load skill in compatible Claude / Agent environment
claude --plugin-dir .

# Run containerized execution wrapper (Reference: containers/README.md)
docker run -i --rm \
  --network=none \
  -v "$(pwd):/codebase:ro" \
  -v "$(pwd)/audit-results:/output" \
  ghcr.io/cloudflare/security-audit-skill:latest \
  --target /codebase --output /output/report.sarif
```

#### Verification & Health Checks
* Validate SARIF schema compliance (`sarif-2.1.0.json`).
* Verify that test harness findings confirm reproducible execution traces before flagging high-severity reports.

---

### 4.2 Cloudflare MCP Server (`cloudflare/mcp-server-cloudflare`)

* **Primary Repository**: [cloudflare/mcp-server-cloudflare](https://github.com/cloudflare/mcp-server-cloudflare)
* **Public Documentation Endpoint**: `https://docs.mcp.cloudflare.com/mcp`
* **Account API Endpoint**: `https://mcp.cloudflare.com/mcp`

#### Setup & MCP Configuration
```json
{
  "mcpServers": {
    "cloudflare-docs": {
      "url": "https://docs.mcp.cloudflare.com/mcp"
    },
    "cloudflare-api": {
      "url": "https://mcp.cloudflare.com/mcp",
      "headers": {
        "Authorization": "<REDACTED>"
      }
    }
  }
}
```

#### Permissions & Token Scopes
* **`docs.mcp.cloudflare.com`**: Zero authentication required. Public read-only documentation search and reference lookup.
* **`mcp.cloudflare.com`**: Requires Cloudflare API Token with strict read-only permissions:
  * `Account` -> `Workers Scripts: Read`
  * `Account` -> `Account Analytics: Read`
  * `Account` -> `Audit Logs: Read`
* **Forbidden Permissions**: Do **NOT** grant `Edit`, `Write`, or `Zone Settings` permissions to AI agent MCP endpoints.

#### Usage Commands & MCP Tool Calls
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "search_docs",
    "arguments": {
      "query": "Workers AI security and secret binding best practices"
    }
  }
}
```

#### Verification & Health Checks
```bash
# Verify unauthenticated connection to Cloudflare Docs MCP Server via HTTP SSE / POST endpoint
curl -X POST https://docs.mcp.cloudflare.com/mcp \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
```

---

### 4.3 Cloudflare Wrangler CLI & Worker Audit Commands

* **Primary Repository**: [cloudflare/workers-sdk](https://github.com/cloudflare/workers-sdk)
* **Documentation**: [developers.cloudflare.com/workers/wrangler](https://developers.cloudflare.com/workers/wrangler)

#### Installation & Setup Commands
```bash
# Install Wrangler locally as a development dependency
npm install -D wrangler

# Verify login status or set non-interactive API token
export CLOUDFLARE_API_TOKEN="your-read-only-api-token"
```

#### Permissions & Scopes
* Cloudflare API Token scopes: `Workers Scripts: Read`, `User Details: Read`, `Audit Logs: Read`.

#### Usage Commands
```bash
# Verify identity, active account ID, and token validity
npx wrangler whoami

# List configured secrets (names only, values are redacted)
npx wrangler secret list

# Inspect recent deployments and deployment IDs
npx wrangler deployments list

# Tail Worker real-time logs for security auditing
npx wrangler tail --format=pretty
```

#### Verification & Health Checks
```bash
# Verify Wrangler version
npx wrangler --version

# Verify active account authentication and token permissions
npx wrangler whoami
```

---

## 5. Summary Matrix: Tool, Transport, Permissions & Verification

| Tool / Server | Source Repository | Transport / Interface | Required Scopes / Permissions | Primary Verification Check | Sandbox Isolation Level |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **GitHub MCP Server** | `github/github-mcp-server` | `stdio` / Docker / HTTP SSE | PAT: `Contents: Read-only`, `Issues: Read-only`, `Metadata: Read-only` | `docker run --rm ghcr.io/github/github-mcp-server:latest --version` | High (Docker `--read-only` container) |
| **GitHub CLI (`gh`)** | `cli/cli` | CLI Stdio | OAuth: `repo:status`, `read:org`, `read:user` | `gh auth status` | Medium (User execution boundary) |
| **CodeQL CLI** | `github/codeql-action` | CLI / GitHub Actions | Actions: `security-events: write`, `contents: read` | `codeql --version` | Medium (CI runner workspace) |
| **Playwright MCP** | `microsoft/playwright-mcp` | `stdio` | Node.js 20+, `--isolated` profile flag | `npx -y @playwright/mcp@latest --help` | High (`--isolated` browser profile) |
| **Vitest** | `vitest-dev/vitest` | CLI | Local workspace read/write | `npx vitest --version` | Low (Workspace directory) |
| **Pytest** | `pytest-dev/pytest` | CLI | Local virtual environment read/write | `pytest --version` | Low (Python venv) |
| **Semgrep** | `semgrep/semgrep` | CLI / Docker | Local codebase read-only | `semgrep --version` | Medium (Offline scan container) |
| **Trivy** | `aquasecurity/trivy` | CLI / Docker | Local filesystem read, Docker socket (optional) | `trivy --version` | Medium (Container/FS scanner) |
| **Ruff / ESLint** | `astral-sh/ruff`, `eslint/eslint` | CLI | Local workspace read-only | `ruff --version` | Low (Workspace directory) |
| **Cloudflare Security Audit Skill** | `cloudflare/security-audit-skill` | Agent Skill / Docker | Ephemeral container, read-only rootfs | SARIF schema validation & test harness output | Very High (Ephemeral Docker `--network=none`) |
| **Cloudflare MCP Server** | `cloudflare/mcp-server-cloudflare` | Remote HTTP SSE | Docs: None (Zero-auth); API: `Workers Scripts: Read`, `Audit Logs: Read` | `POST https://docs.mcp.cloudflare.com/mcp` | High (Remote API Gateway proxy) |
| **Wrangler CLI** | `cloudflare/workers-sdk` | CLI Stdio | API Token: `Workers Scripts: Read`, `User Details: Read` | `npx wrangler whoami` | Medium (Developer CLI session) |
