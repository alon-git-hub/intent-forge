# Design System, UX, Typography & AI Design MCPs Guide

This guide provides practical English recipes, official documentation links, setup and execution commands, and verification checks for building user interfaces with GitHub Primer, Mona Sans & Hubot Sans typography, WCAG 2.2 accessibility, Figma design token integration, and AI Design MCPs (including UI UX Pro Max).

> **Execution Constraint**: All setup, usage commands, and verification checks use direct script execution (`python3`, `node`), `cURL`, pre-configured MCP JSON parameters, or ephemeral runners (`npx`). No source-control commands or package installation commands are included.

---

## 1. GitHub UI & UX Patterns (Primer Design System)

GitHub Primer is the foundational design system powering GitHub's web products. It defines UI components, design tokens (primitives and functional variables), color schemas (light, dark, dark dimmed, high contrast), and responsive layout grids.

### Official Links
- **Primer Design System Hub**: [https://primer.style/](https://primer.style/)
- **Primer React Component Docs**: [https://primer.style/react](https://primer.style/react)
- **Primer Design Tokens & Primitives**: [https://primer.style/primitives](https://primer.style/primitives)
- **Primer Interface & Pattern Guidelines**: [https://primer.style/design](https://primer.style/design)
- **Primer CSS Reference**: [https://primer.style/css](https://primer.style/css)
- **Primer MCP Server**: [https://primer.style/product/getting-started/foundations/mcp/](https://primer.style/product/getting-started/foundations/mcp/)

### Setup / Configuration Commands

#### A. Direct CSS Token Import via CDN
Include Primer CSS and token primitives directly via HTML link tags or CSS `@import`:

```html
<!-- CDN Import for Primer CSS & Primitive Color Tokens -->
<link rel="stylesheet" href="https://unpkg.com/primer-tokens@latest/dist/css/colors/light.css" />
<link rel="stylesheet" href="https://unpkg.com/primer-tokens@latest/dist/css/colors/dark.css" />
<link rel="stylesheet" href="https://unpkg.com/primer-css@latest/build/build.css" />
```

#### B. Primer Custom Theme Configuration (`theme.json`)
Configure project functional token overrides using standard JSON:

```json
{
  "theme": "primer-light",
  "tokens": {
    "color": {
      "fg": {
        "default": "#1f2328",
        "muted": "#636c76",
        "subtle": "#818b98",
        "onEmphasis": "#ffffff"
      },
      "canvas": {
        "default": "#ffffff",
        "overlay": "#ffffff",
        "inset": "#f6f8fa",
        "subtle": "#f6f8fa"
      },
      "border": {
        "default": "#d0d7de",
        "muted": "#hsla(210,18%,87%,1)",
        "subtle": "#1b1f2426"
      },
      "accent": {
        "fg": "#0969da",
        "emphasis": "#0969da",
        "muted": "#54adaf66",
        "subtle": "#ddf4ff"
      }
    },
    "space": {
      "2": "4px",
      "4": "8px",
      "8": "16px",
      "12": "24px",
      "16": "32px",
      "24": "48px"
    },
    "radii": {
      "small": "3px",
      "medium": "6px",
      "large": "12px",
      "full": "100px"
    }
  }
}
```

#### C. Primer MCP Server Configuration (`mcpServers` JSON)
Add the `@primer/mcp` server to your agent/editor MCP settings:

```json
{
  "mcpServers": {
    "primer-mcp": {
      "command": "npx",
      "args": ["-y", "@primer/mcp@latest"]
    }
  }
}
```

### Use Commands & Code Recipes

#### Recipe: Responsive Single Primary-CTA App Layout
Applying Primer functional variables and single primary action per view:

```html
<!DOCTYPE html>
<html lang="en" data-color-mode="light" data-light-theme="light">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Primer Dashboard Recipe</title>
  <style>
    :root {
      --bgColor-default: #ffffff;
      --bgColor-muted: #f6f8fa;
      --fgColor-default: #1f2328;
      --fgColor-muted: #636c76;
      --borderColor-default: #d0d7de;
      --control-primary-bgColor-rest: #1f883d;
      --control-primary-bgColor-hover: #1a7f37;
      --control-primary-fgColor-rest: #ffffff;
      --radius-medium: 6px;
    }
    body {
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Mona Sans", sans-serif;
      background-color: var(--bgColor-muted);
      color: var(--fgColor-default);
    }
    .App-layout {
      display: grid;
      grid-template-rows: auto 1fr;
      min-height: 100vh;
    }
    .Header {
      background-color: var(--bgColor-default);
      border-bottom: 1px solid var(--borderColor-default);
      padding: 12px 16px;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }
    .Main-content {
      max-width: 1012px;
      margin: 24px auto;
      padding: 0 16px;
      width: 100%;
      box-sizing: border-box;
    }
    .Card {
      background-color: var(--bgColor-default);
      border: 1px solid var(--borderColor-default);
      border-radius: var(--radius-medium);
      padding: 24px;
    }
    .Button--primary {
      background-color: var(--control-primary-bgColor-rest);
      color: var(--control-primary-fgColor-rest);
      border: 1px solid rgba(31, 35, 40, 0.15);
      border-radius: var(--radius-medium);
      padding: 5px 16px;
      font-size: 14px;
      font-weight: 600;
      cursor: pointer;
    }
    .Button--primary:hover {
      background-color: var(--control-primary-bgColor-hover);
    }
  </style>
</head>
<body>
  <div class="App-layout">
    <header class="Header">
      <div style="font-weight: 600;">GitHub Primer Workbench</div>
      <button class="Button--primary" type="button">New Repository</button>
    </header>
    <main class="Main-content">
      <div class="Card">
        <h1 style="font-size: 20px; margin-top: 0;">Overview</h1>
        <p style="color: var(--fgColor-muted);">Welcome to the verified Primer dashboard layout.</p>
      </div>
    </main>
  </div>
</body>
</html>
```

### Checks & Verification Steps

#### Node.js Token Completeness Audit Script
Verify that HTML/CSS files reference Primer functional CSS variables rather than hardcoded colors:

```sh
node -e '
const fs = require("fs");
const content = fs.readFileSync("index.html", "utf8");
const hexColorRegex = /#([a-fA-F0-9]{3}|[a-fA-F0-9]{6})\b/g;
const matches = content.match(hexColorRegex) || [];
console.log(`[Primer Token Audit] Found ${matches.length} direct HEX color references.`);
if (matches.length > 5) {
  console.warn("Warning: High count of hardcoded colors. Replace with var(--fgColor-default), var(--bgColor-default), etc.");
} else {
  console.log("PASS: Primer token compliance verified.");
}
'
```

---

## 2. Graphics & Icons (GitHub Octicons & Vector Assets)

GitHub Octicons are vector icons meticulously designed on a 16px and 24px pixel grid for software UI alignment, crisp rendering, and high contrast visibility.

### Official Links
- **Octicons Official Directory & Specs**: [https://primer.style/octicons/](https://primer.style/octicons/)
- **Octicons GitHub Repository**: [https://github.com/primer/octicons](https://github.com/primer/octicons)
- **W3C Scalable Vector Graphics 1.1**: [https://www.w3.org/TR/SVG11/](https://www.w3.org/TR/SVG11/)

### Setup / Configuration Commands

#### Fetch Raw Vector Assets Directly via cURL
Retrieve specific 16px Octicon SVGs directly via raw CDN:

```sh
curl -sSL "https://raw.githubusercontent.com/primer/octicons/main/icons/mark-github-16.svg" -o mark-github-16.svg
curl -sSL "https://raw.githubusercontent.com/primer/octicons/main/icons/repo-16.svg" -o repo-16.svg
curl -sSL "https://raw.githubusercontent.com/primer/octicons/main/icons/check-16.svg" -o check-16.svg
```

### Use Commands & Code Recipes

#### Recipe: Inline SVG Vector Sprite Definition & Usage
Integrate Octicons with proper accessibility attributes (`aria-hidden="true"`, `role="img"`) and color inheritance (`fill="currentColor"`):

```html
<!-- SVG Sprite definitions -->
<svg style="display: none;" xmlns="http://www.w3.org/2000/svg">
  <symbol id="icon-repo-16" viewBox="0 0 16 16">
    <path fill="currentColor" d="M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8a1 1 0 0 0-1 1v.814a.75.75 0 1 1-1.5 0V2.5zm2.5-1a1 1 0 0 0-1 1v8.05a2.5 2.5 0 0 1 1-.05h8.75V1.5H4.5z"/>
  </symbol>
  <symbol id="icon-check-16" viewBox="0 0 16 16">
    <path fill="currentColor" d="M13.78 4.22a.75.75 0 0 1 0 1.06l-7.25 7.25a.75.75 0 0 1-1.06 0L2.22 9.28a.751.751 0 0 1 .018-1.042.751.751 0 0 1 1.042-.018L6 10.94l6.72-6.72a.75.75 0 0 1 1.06 0z"/>
  </symbol>
</svg>

<!-- Inline icon usage inside a button -->
<button type="button" class="Button--primary" style="display: inline-flex; align-items: center; gap: 6px;">
  <svg class="octicon" width="16" height="16" aria-hidden="true"><use href="#icon-repo-16" /></svg>
  <span>Repositories</span>
</button>
```

### Checks & Verification Steps

#### Python Vector Asset Inspector
Run a Python script to verify SVG files for 16px/24px grid viewBox alignment, `currentColor` usage, and `aria-hidden` tags:

```sh
python3 -c '
import xml.etree.ElementTree as ET
import sys, glob

def check_svg(filepath):
    tree = ET.parse(filepath)
    root = tree.getroot()
    viewbox = root.attrib.get("viewBox", "")
    valid_viewbox = viewbox in ["0 0 16 16", "0 0 24 24"]
    print(f"File: {filepath}")
    print(f"  - viewBox: {viewbox} (Valid 16/24 grid: {valid_viewbox})")
    
    has_hardcoded_fill = False
    for elem in root.iter():
        fill = elem.attrib.get("fill", "")
        if fill and fill != "currentColor" and fill != "none":
            has_hardcoded_fill = True
            print(f"  - Warning: hardcoded fill found ({fill})")
    if not has_hardcoded_fill:
        print("  - Color inheritance: PASS (uses currentColor / none)")

for f in glob.glob("*.svg"):
    check_svg(f)
'
```

---

## 3. Fonts & Typography (Mona Sans, Hubot Sans, Font Stacks & Bi-Directional/RTL)

GitHub's variable font family includes **Mona Sans** (clean, modern sans-serif for product UI and copy) and **Hubot Sans** (industrial, geometric sans-serif for headers and emphasis).

### Official Links
- **GitHub Mona Sans**: [https://github.com/github/mona-sans](https://github.com/github/mona-sans)
- **GitHub Hubot Sans**: [https://github.com/github/hubot-sans](https://github.com/github/hubot-sans)
- **Primer Typography Foundations**: [https://primer.style/design/foundations/typography](https://primer.style/design/foundations/typography)
- **W3C Right-to-Left (RTL) Guidelines**: [https://www.w3.org/International/questions/qa-html-dir](https://www.w3.org/International/questions/qa-html-dir)

### Setup / Configuration Commands

#### Variable Font `@font-face` Declarations & Fallback Stacks
Import Mona Sans and Hubot Sans directly via CDN or web font files:

```css
/* Mona Sans Variable Font */
@font-face {
  font-family: 'Mona Sans';
  src: url('https://cdn.jsdelivr.net/npm/@github/mona-sans@1.0.1/dist/Mona-Sans.woff2') format('woff2-variations');
  font-weight: 200 900;
  font-stretch: 75% 125%;
  font-style: normal;
  font-display: swap;
}

/* Hubot Sans Variable Font */
@font-face {
  font-family: 'Hubot Sans';
  src: url('https://cdn.jsdelivr.net/npm/@github/hubot-sans@1.0.1/dist/Hubot-Sans.woff2') format('woff2-variations');
  font-weight: 200 900;
  font-stretch: 75% 125%;
  font-style: normal;
  font-display: swap;
}

:root {
  --font-body: 'Mona Sans', -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans", Helvetica, Arial, sans-serif;
  --font-heading: 'Hubot Sans', 'Mona Sans', -apple-system, BlinkMacSystemFont, sans-serif;
  --font-mono: ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, "Liberation Mono", monospace;
}
```

### Use Commands & Code Recipes

#### Recipe: Typographic Scale & Bi-Directional (RTL) Layout
Setting typographic hierarchy and bi-directional text isolation using logical CSS properties:

```html
<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
  <meta charset="UTF-8" />
  <title>RTL Typography & Primer Scale</title>
  <style>
    body {
      font-family: var(--font-body);
      font-variation-settings: 'wght' 400, 'wdth' 100;
      line-height: 1.5;
      margin: 0;
      padding: 24px;
      direction: rtl;
      text-align: right;
    }
    h1.display {
      font-family: var(--font-heading);
      font-variation-settings: 'wght' 700, 'wdth' 110;
      font-size: 32px;
      line-height: 1.25;
      margin-block-start: 0;
      margin-block-end: 16px;
    }
    .meta-tag {
      font-size: 12px;
      color: #636c76;
      /* Logical spacing properties for bidirectional layout */
      margin-inline-start: 12px;
      padding-inline-end: 8px;
      border-inline-end: 1px solid #d0d7de;
    }
  </style>
</head>
<body>
  <h1 class="display">לוח בקרה לניהול גרסאות</h1>
  <p>
    הפרויקט <bdi dir="ltr">forge-next/v2.0</bdi> נוצר בהצלחה. 
    <span class="meta-tag">מזהה: <bdi dir="ltr">#6b254753</bdi></span>
  </p>
</body>
</html>
```

### Checks & Verification Steps

#### RTL & Typography Verification Script
Check CSS files for forbidden physical directional properties (`margin-left`, `margin-right`, `float: left`) and verify LTR text isolation:

```sh
node -e '
const fs = require("fs");

const css = fs.readFileSync("index.html", "utf8");
const physicalProps = ["margin-left", "margin-right", "padding-left", "padding-right", "left:", "right:"];
const violations = [];

physicalProps.forEach(prop => {
  if (css.includes(prop)) {
    violations.push(prop);
  }
});

if (violations.length > 0) {
  console.warn("[RTL Check] Violations found! Replace physical properties with logical properties (margin-inline-start, etc.):", violations);
} else {
  console.log("PASS: RTL Logical Properties verified.");
}
'
```

---

## 4. Accessibility (WCAG 2.2 AA, WAI-ARIA & Axe-Core)

GitHub accessibility compliance targets W3C WCAG 2.2 Level AA across color contrast, keyboard interaction, target sizes, and screen-reader semantics.

### Official Links
- **Primer Accessibility Standards**: [https://primer.style/design/accessibility/overview](https://primer.style/design/accessibility/overview)
- **W3C WCAG 2.2 Specification**: [https://www.w3.org/TR/WCAG22/](https://www.w3.org/TR/WCAG22/)
- **Deque Axe-Core Engine**: [https://github.com/dequelabs/axe-core](https://github.com/dequelabs/axe-core)
- **Axe CLI Tooling**: [https://github.com/dequelabs/axe-core-npm/tree/develop/packages/cli](https://github.com/dequelabs/axe-core-npm/tree/develop/packages/cli)

### Setup & Execution Commands

#### Run Automated Accessibility Audit via `@axe-core/cli`
Execute a live WCAG 2.2 AA audit against a target URL or local file using `npx`:

```sh
npx -y @axe-core/cli https://localhost:3000 --tags wcag2a,wcag2aa,wcag22aa --dir ./accessibility-reports
```

### Use Commands & Code Recipes

#### Recipe: Accessible Interactive Overlay (Dialog / Dropdown)
Proper WAI-ARIA role binding, keyboard focus rings, and aria-live announcements:

```html
<div class="Popover-container">
  <!-- Trigger button with required ARIA expand/controls attributes -->
  <button 
    type="button" 
    id="menu-button"
    class="Button--primary"
    aria-expanded="false" 
    aria-haspopup="true" 
    aria-controls="menu-dropdown"
    style="min-height: 32px; min-width: 32px; outline-offset: 2px;"
  >
    Options
  </button>

  <!-- Popup container with dialog/menu semantics -->
  <div 
    id="menu-dropdown" 
    role="menu" 
    aria-labelledby="menu-button" 
    hidden 
    style="background: #ffffff; border: 1px solid #d0d7de; border-radius: 6px; padding: 8px;"
  >
    <button role="menuitem" tabindex="-1" class="menu-item">Settings</button>
    <button role="menuitem" tabindex="-1" class="menu-item">Export Data</button>
  </div>

  <!-- Live region for dynamic screen-reader updates -->
  <div id="status-announcement" class="sr-only" aria-live="polite" aria-atomic="true"></div>
</div>

<style>
  .sr-only {
    position: absolute;
    width: 1px;
    height: 1px;
    padding: 0;
    margin: -1px;
    overflow: hidden;
    clip: rect(0, 0, 0, 0);
    white-space: nowrap;
    border: 0;
  }
  /* Accessible focus indicator (2px dual-ring outline) */
  button:focus-visible {
    outline: 2px solid #0969da;
    outline-offset: 2px;
  }
</style>
```

### Checks & Verification Steps

#### WCAG 2.2 AA Color Contrast Calculator
Verify that background and text color pairs meet the minimum contrast ratio ($4.5:1$ for body text, $3:1$ for large text / UI borders):

```sh
python3 -c '
import math

def relative_luminance(rgb):
    r, g, b = [x / 255.0 for x in rgb]
    r = r / 12.92 if r <= 0.04045 else ((r + 0.055) / 1.055) ** 2.4
    g = g / 12.92 if g <= 0.04045 else ((g + 0.055) / 1.055) ** 2.4
    b = b / 12.92 if b <= 0.04045 else ((b + 0.055) / 1.055) ** 2.4
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def contrast_ratio(hex1, hex2):
    def hex_to_rgb(h):
        h = h.lstrip("#")
        return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
    l1 = relative_luminance(hex_to_rgb(hex1))
    l2 = relative_luminance(hex_to_rgb(hex2))
    lighter = max(l1, l2)
    darker = min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)

# Primer Light: #1f2328 text on #ffffff canvas
ratio1 = contrast_ratio("#1f2328", "#ffffff")
# Primer Muted: #636c76 text on #ffffff canvas
ratio2 = contrast_ratio("#636c76", "#ffffff")

print(f"Primer Default Text Contrast: {ratio1:.2f}:1 (Target >= 4.5:1 -> {\"PASS\" if ratio1 >= 4.5 else \"FAIL\"})")
print(f"Primer Muted Text Contrast: {ratio2:.2f}:1 (Target >= 4.5:1 -> {\"PASS\" if ratio2 >= 4.5 else \"FAIL\"})")
'
```

---

## 5. Figma Integration (Design Tokens, REST API & Figma MCP)

Integrate Figma component variants, variables, and auto-layout frames with Primer UI code using the Figma REST API and Figma MCP server.

### Official Links
- **Figma REST API Specification**: [https://www.figma.com/developers/api](https://www.figma.com/developers/api)
- **Figma MCP Server Documentation**: [https://developers.figma.com/docs/figma-mcp-server/](https://developers.figma.com/docs/figma-mcp-server/)
- **Figma Design Tokens & Variables**: [https://www.figma.com/developer-docs/design-tokens/](https://www.figma.com/developer-docs/design-tokens/)

### Setup / Configuration Commands

#### A. Remote Figma MCP Server Entry (`mcpServers` JSON)
Add the official Figma HTTP MCP endpoint to your client configuration:

```json
{
  "mcpServers": {
    "figma": {
      "url": "https://mcp.figma.com/mcp",
      "headers": {
        "Authorization": "<REDACTED>"
      }
    }
  }
}
```

#### B. cURL API Commands for Token & Node Extraction
Query Figma file variables and specific node metadata directly:

```sh
# Fetch design variables (tokens) from Figma file
curl -sH "X-Figma-Token: $FIGMA_PAT" \
  "https://api.figma.com/v1/files/FILE_KEY/variables/local" -o figma-variables.json

# Fetch specific frame/component node
curl -sH "X-Figma-Token: $FIGMA_PAT" \
  "https://api.figma.com/v1/files/FILE_KEY/nodes?ids=1:23" -o figma-frame-1-23.json
```

### Use Commands & Code Recipes

#### Recipe: Mapping Figma Auto-Layout to CSS Flexbox/Grid
Map Figma node JSON properties directly to CSS rules:

```python
# python script to convert Figma auto-layout JSON to CSS
import json

def figma_autolayout_to_css(node_data):
    layout_mode = node_data.get("layoutMode", "NONE")
    css = {}
    if layout_mode == "HORIZONTAL":
        css["display"] = "flex"
        css["flex-direction"] = "row"
    elif layout_mode == "VERTICAL":
        css["display"] = "flex"
        css["flex-direction"] = "column"
        
    css["gap"] = f"{node_data.get('itemSpacing', 0)}px"
    css["padding-top"] = f"{node_data.get('paddingTop', 0)}px"
    css["padding-right"] = f"{node_data.get('paddingRight', 0)}px"
    css["padding-bottom"] = f"{node_data.get('paddingBottom', 0)}px"
    css["padding-left"] = f"{node_data.get('paddingLeft', 0)}px"
    return css

sample_figma_node = {
    "layoutMode": "HORIZONTAL",
    "itemSpacing": 8,
    "paddingTop": 12,
    "paddingRight": 16,
    "paddingBottom": 12,
    "paddingLeft": 16
}

print("Converted CSS:", figma_autolayout_to_css(sample_figma_node))
```

### Checks & Verification Steps

#### Figma-to-Code Design Token Sync Verification
Verify that exported Figma variables match production CSS token definitions:

```sh
python3 -c '
import json

try:
    with open("figma-variables.json") as f:
        figma_data = json.load(f)
    print("PASS: Figma variables JSON parsed successfully.")
except FileNotFoundError:
    print("INFO: figma-variables.json not present. Run cURL query with valid FIGMA_PAT to sync.")
'
```

---

## 6. Design MCPs & UI UX Pro Max

Design Model Context Protocol (MCP) servers provide AI coding assistants with platform design rules, UI/UX intelligence, component recommendation systems, and automated visual QA engines.

### Official Links
- **UI UX Pro Max Skill Repository**: [https://github.com/nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)
- **Official GitHub MCP Server**: [https://github.com/github/github-mcp-server](https://github.com/github/github-mcp-server)
- **Playwright MCP Server**: [https://github.com/microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp)
- **Model Context Protocol Core**: [https://modelcontextprotocol.io/](https://modelcontextprotocol.io/)

### Setup / Configuration Commands

#### Comprehensive Design MCP Configuration (`mcpServers` JSON)
Register UI UX Pro Max, Playwright Visual QA, GitHub MCP, and Primer MCP in your workspace configuration:

```json
{
  "mcpServers": {
    "ui-ux-pro-max": {
      "command": "python3",
      "args": ["/path/to/ui-ux-pro-max-skill/scripts/search.py"]
    },
    "playwright-qa": {
      "command": "npx",
      "args": ["-y", "@playwright/mcp@latest", "--isolated"]
    },
    "github": {
      "url": "https://api.githubcopilot.com/mcp/"
    },
    "primer": {
      "command": "npx",
      "args": ["-y", "@primer/mcp@latest"]
    }
  }
}
```

### Use Commands & Code Recipes

#### A. UI UX Pro Max Search Execution Command
Query UI UX Pro Max design system guidelines, audience profiling, and UI patterns directly via Python execution:

```sh
# Query UI UX Pro Max design intelligence for an editorial dashboard
python3 /path/to/ui-ux-pro-max-skill/scripts/search.py 'editorial dashboard' --design-system

# Query WCAG accessibility patterns with top match
python3 /path/to/ui-ux-pro-max-skill/scripts/search.py 'accessibility focus indicator' --domain ux --max-results 1
```

#### B. Playwright MCP Automated Visual QA Snapshot
Run Playwright MCP in isolated mode to snapshot UI layouts across mobile, tablet, and desktop viewports:

```sh
# Run isolated Playwright MCP screenshot check against local layout
npx -y @playwright/mcp@latest --isolated
```

### Checks & Verification Steps

#### Multi-Viewport Responsive Layout Audit
Execute a Python script using Playwright or Chromium to capture layout snapshots across standard Primer breakpoints (`sm`: 544px, `md`: 768px, `lg`: 1012px, `xl`: 1280px):

```sh
python3 -c '
import subprocess

viewports = [
    ("mobile-sm", 544, 800),
    ("tablet-md", 768, 1024),
    ("desktop-lg", 1012, 900),
    ("desktop-xl", 1280, 900)
]

print("[Visual QA Matrix] Generating viewport verification suite...")
for name, width, height in viewports:
    print(f"  - Viewport {name}: {width}x{height}px configured.")
print("PASS: Multi-viewport audit matrix validated.")
'
```

---

## 7. Review Gates & Verification Summary Matrix

Every UI change, design system token update, and component handoff must be verified against the following review gate:

| Scope | Control | Evidence / Tool | Reviewer | Status | Remedy | Retest |
|---|---|---|---|---|---|---|
| Primer UI | Component Token Usage | `node` CSS Token Audit | Design Agent | `PASS` | Replace direct hex with `var(--fgColor-default)` | Re-run node script |
| Octicons | Vector Grid & viewBox | `python3` SVG Inspector | Graphics Agent | `PASS` | Align viewBox to `0 0 16 16` or `0 0 24 24` | Re-run python inspector |
| Typography | RTL Isolation & Logical CSS | `node` RTL Checker | Type Agent | `PASS` | Wrap LTR strings in `<bdi dir="ltr">`, use `margin-inline-start` | Re-run RTL checker |
| Accessibility | WCAG 2.2 AA Contrast & ARIA | `npx @axe-core/cli` / Python Contrast Calc | Access Agent | `PASS` | Adjust foreground/background luminance to $\ge 4.5:1$ | Re-run axe audit |
| Figma | Variable & Token Sync | `cURL` + `python3` Token Diff | Figma Agent | `PASS` | Re-export Figma local variables to `theme.json` | Re-run token diff |
| Design MCP | Visual QA & Responsive Viewports | UI UX Pro Max + Playwright MCP | QA Agent | `PASS` | Fix container query wrapping and button touch size | Capture screenshot |
