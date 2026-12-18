# Local Data Tools & MCP Reference Guide

A comprehensive guide to popular open-source GitHub tools and Model Context Protocol (MCP) integrations for document processing, PDF extraction, tabular analytics, charting, and local data analysis.

---

## Tool Overview & Decision Matrix

| Category | Primary CLI / Python Tool | MCP Server Option | Primary Use Case |
|---|---|---|---|
| **Docs** | [Pandoc](https://github.com/jgm/pandoc), [MarkItDown](https://github.com/microsoft/markitdown) | `mcp-server-fetch`, `mcp-server-convert` | Document conversion & text extraction |
| **PDF** | [Docling](https://github.com/DS4SD/docling), [Marker](https://github.com/VikParuchuri/marker), [pdfplumber](https://github.com/jsvine/pdfplumber) | `mcp-server-pdf`, `mcp-md2pdf` | Layout-aware PDF extraction & compilation |
| **Tabular Data** | [DuckDB](https://github.com/duckdb/duckdb), [Polars](https://github.com/pola-rs/polars), [csvkit](https://github.com/wireservice/csvkit) | `mcp-server-duckdb`, `mcp-server-sqlite` | SQL OLAP queries, DataFrames, CSV processing |
| **Charts** | [Mermaid CLI](https://github.com/mermaid-js/mermaid-cli), [Plotly.py](https://github.com/plotly/plotly.py), [Graphviz](https://github.com/graphviz/graphviz) | `mcp-chart-server` | Diagramming, statistical graphics, node graphs |
| **Local Analysis** | [Datasette](https://github.com/simonw/datasette), [Marimo](https://github.com/marimo-team/marimo), [nbconvert](https://github.com/jupyter/nbconvert) | `mcp-server-filesystem` | Interactive web UI, reactive notebooks, sandboxed execution |

---

## 1. Documentation & Text Processing (Docs)

### Pandoc
Universal document converter supporting conversion between Markdown, HTML, PDF, Word, EPUB, and LaTeX.

- **Primary Link:** [https://github.com/jgm/pandoc](https://github.com/jgm/pandoc)
- **Setup & Use Commands:**
  ```bash
  # Convert Markdown to HTML
  pandoc input.md -f markdown -t html -o output.html --standalone

  # Convert Word Document (.docx) to Markdown
  pandoc input.docx -f docx -t markdown -o output.md

  # Convert Markdown to PDF (via pdflatex or typst engine)
  pandoc report.md -o report.pdf --pdf-engine=typst
  ```
- **Limitations:**
  - Direct PDF output requires an external PDF engine (e.g., Typst, LaTeX, or wkhtmltopdf).
  - Highly complex document layouts (e.g. multi-column magazine pages or nested table spans) may lose precise visual positioning during round-trip conversions.
- **Test Case:**
  - *Input:* Create `test_input.md` with headers, bullet list, and a 2x2 markdown table.
  - *Command:* `pandoc test_input.md -o test_output.html`
  - *Verification:* Check exit code `0` and verify `<table` and `<h1>` tags exist in `test_output.html`.

---

### MarkItDown
Microsoft utility designed to convert various document formats (PDF, Word, Excel, PowerPoint, HTML, Audio) into Markdown optimized for LLM consumption.

- **Primary Link:** [https://github.com/microsoft/markitdown](https://github.com/microsoft/markitdown)
- **Setup & Use Commands:**
  ```bash
  # CLI conversion of Excel spreadsheet to Markdown
  markitdown financial_report.xlsx > financial_report.md

  # CLI conversion of PowerPoint presentation
  markitdown slides.pptx -o slides.md
  ```
  ```python
  # Python API Usage
  from markitdown import MarkItDown

  md = MarkItDown()
  result = md.convert("document.docx")
  print(result.text_content)
  ```
- **Limitations:**
  - Relies on underlying libraries (like `pdfminer.six` or `openpyxl`) which can fail on corrupted or encrypted documents.
  - OCR for images inside documents requires optional vision model weights or Tesseract dependencies.
- **Test Case:**
  - *Input:* A multi-sheet `.xlsx` file containing numeric tables.
  - *Command:* `markitdown sample.xlsx > sample.md`
  - *Verification:* Inspect `sample.md` to ensure pipe tables (`| Header 1 | Header 2 |`) are generated for all populated sheets.

---

### Fetch & Document Conversion MCP Options
Model Context Protocol servers allowing LLMs to fetch web docs and convert local structured documents directly into LLM context.

- **Primary Links:**
  - Fetch MCP: [https://github.com/modelcontextprotocol/servers/tree/main/src/fetch](https://github.com/modelcontextprotocol/servers/tree/main/src/fetch)
  - Convert MCP: [https://github.com/demo112/mcp-server-convert](https://github.com/demo112/mcp-server-convert)
- **Setup & Use Commands:**
  ```json
  // claude_desktop_config.json snippet
  {
    "mcpServers": {
      "fetch": {
        "command": "uvx",
        "args": ["mcp-server-fetch"]
      },
      "convert": {
        "command": "npx",
        "args": ["-y", "@demo112/mcp-server-convert"]
      }
    }
  }
  ```
  ```json
  // MCP Tool Call Example (fetch)
  {
    "name": "fetch",
    "arguments": {
      "url": "https://docs.python.org/3/",
      "max_length": 5000
    }
  }
  ```
- **Limitations:**
  - Fetch MCP is bounded by target server rate limits and JavaScript rendering requirements (HTML-only scraper).
  - Convert MCP requires local Node.js runtime and memory limits apply to large file buffers.
- **Test Case:**
  - *Input:* Call MCP `fetch` tool with `url: "https://example.com"`.
  - *Verification:* Response contains clean Markdown text string representing the web page body.

---

## 2. PDF Parsing, Extraction & Conversion

### Docling
IBM's document processing tool that parses PDF and office formats with high visual layout fidelity into Markdown and JSON.

- **Primary Link:** [https://github.com/DS4SD/docling](https://github.com/DS4SD/docling)
- **Setup & Use Commands:**
  ```bash
  # CLI conversion of PDF to Markdown
  docling sample_paper.pdf --to md --output ./output_dir
  ```
  ```python
  # Python API Usage
  from docling.document_converter import DocumentConverter

  converter = DocumentConverter()
  result = converter.convert("sample_paper.pdf")
  print(result.document.export_to_markdown())
  ```
- **Limitations:**
  - AI layout models require noticeable CPU/GPU resources during model loading.
  - Multi-hundred page documents process slowly without batched GPU execution.
- **Test Case:**
  - *Input:* A 2-column academic PDF with embedded figures and tables.
  - *Command:* `docling input.pdf --to md`
  - *Verification:* Verify reading order follows proper multi-column sequence without interleaving left and right column sentences.

---

### Marker
Deep-learning based PDF-to-Markdown converter targeting academic papers, books, and documents with math formulas and code blocks.

- **Primary Link:** [https://github.com/VikParuchuri/marker](https://github.com/VikParuchuri/marker)
- **Setup & Use Commands:**
  ```bash
  # Convert a single PDF file
  marker_single sample.pdf ./output_folder --batch_multiplier 2

  # Convert a folder of PDFs in parallel
  marker ./pdf_folder ./output_folder --workers 4
  ```
- **Limitations:**
  - High VRAM footprint (~3-5GB VRAM recommended for optimal throughput).
  - Higher execution overhead for plain-text non-academic PDFs compared to lightweight parsers like `pypdf`.
- **Test Case:**
  - *Input:* A PDF containing LaTeX mathematical equations ($E=mc^2$).
  - *Command:* `marker_single math.pdf ./out`
  - *Verification:* Check output `.md` file for inline/block LaTeX formulas formatted with `$` and `$$`.

---

### pdfplumber
Precision Python library for extracting text, character metadata, bounding boxes, and tables from PDFs.

- **Primary Link:** [https://github.com/jsvine/pdfplumber](https://github.com/jsvine/pdfplumber)
- **Setup & Use Commands:**
  ```python
  import pdfplumber

  with pdfplumber.open("invoice.pdf") as pdf:
      first_page = pdf.pages[0]
      text = first_page.extract_text()
      tables = first_page.extract_tables()
      for row in tables[0]:
          print(row)
  ```
- **Limitations:**
  - Cannot extract text from scanned images without an external OCR tool (e.g. PyTesseract).
  - Relies on vector line intersection heuristics for table detection, which requires custom parameter tuning for borderless tables.
- **Test Case:**
  - *Input:* A standard vector PDF invoice containing grid lines.
  - *Script:* Run table extraction script on page 1.
  - *Verification:* Output list matches the expected column header names and row count.

---

### PDF & Markdown/PDF MCP Options
Model Context Protocol servers enabling AI agents to read PDF page ranges or render Markdown files into styled PDF documents.

- **Primary Links:**
  - PDF Reader MCP: [https://github.com/Ahren-Y/mcp-server-pdf](https://github.com/Ahren-Y/mcp-server-pdf)
  - MD to PDF MCP: [https://github.com/rayluo88/mcp-md2pdf](https://github.com/rayluo88/mcp-md2pdf)
- **Setup & Use Commands:**
  ```json
  // claude_desktop_config.json snippet
  {
    "mcpServers": {
      "pdf-reader": {
        "command": "python",
        "args": ["-m", "mcp_server_pdf", "--pdf-path", "./data/manuals"]
      },
      "md2pdf": {
        "command": "uvx",
        "args": ["mcp-md2pdf"]
      }
    }
  }
  ```
  ```json
  // MCP Tool Call Example (read_pdf_page)
  {
    "name": "read_pdf_page",
    "arguments": {
      "file_path": "./data/manuals/spec.pdf",
      "page_number": 1
    }
  }
  ```
- **Limitations:**
  - Memory bounds on large PDF payloads; response payload must fit within LLM tool context windows.
  - `mcp-md2pdf` requires local Pandoc installation on the host system.
- **Test Case:**
  - *Input:* Execute `read_pdf_page` with `page_number: 1`.
  - *Verification:* Check that extracted page text is returned as a string payload without binary encoding errors.

---

## 3. Tabular Data Processing & Analytics

### DuckDB
Fast, in-process analytical SQL database management system optimized for OLAP queries directly over CSV, Parquet, JSON, and SQLite files.

- **Primary Link:** [https://github.com/duckdb/duckdb](https://github.com/duckdb/duckdb)
- **Setup & Use Commands:**
  ```bash
  # Execute SQL query directly against a local CSV file
  duckdb -c "SELECT department, AVG(salary) AS avg_sal FROM 'employees.csv' GROUP BY department ORDER BY avg_sal DESC;"

  # Query a Parquet file and export results to JSON
  duckdb -c "COPY (SELECT * FROM 'sales.parquet' WHERE amount > 1000) TO 'high_sales.json' (FORMAT JSON);"
  ```
  ```python
  # Python API Usage
  import duckdb

  con = duckdb.connect()
  df = con.execute("SELECT * FROM 'large_dataset.parquet' LIMIT 10").df()
  print(df)
  ```
- **Limitations:**
  - Embedded OLAP engine designed for single-node analytical processing rather than high-concurrency transactional (OLTP) write operations.
  - Memory usage scales with complex unindexed joins on multi-gigabyte datasets unless streaming options are enabled.
- **Test Case:**
  - *Input:* A 10,000-row CSV file `transactions.csv`.
  - *Command:* `duckdb -c "SELECT COUNT(*) FROM 'transactions.csv';"`
  - *Verification:* Output displays single row with value `10000`.

---

### Polars
Lightning-fast DataFrame library written in Rust, featuring lazy evaluation, parallel execution, and low memory consumption.

- **Primary Link:** [https://github.com/pola-rs/polars](https://github.com/pola-rs/polars)
- **Setup & Use Commands:**
  ```python
  import polars as pl

  # Lazy evaluation pipeline
  q = (
      pl.scan_parquet("data.parquet")
      .filter(pl.col("status") == "active")
      .group_by("region")
      .agg(pl.col("revenue").sum().alias("total_revenue"))
      .sort("total_revenue", descending=True)
  )

  df = q.collect()
  print(df)
  ```
- **Limitations:**
  - Syntax differs from Pandas (e.g. no index manipulation or multi-index); requires expressions API.
  - Strict schema enforcement raises errors on mixed-type columns during CSV parsing.
- **Test Case:**
  - *Input:* Create a sample Parquet file with `region` and `revenue` columns.
  - *Script:* Run the Polars lazy scan pipeline.
  - *Verification:* Check output DataFrame schema and verify `total_revenue` column calculations.

---

### csvkit
A suite of command-line utilities for converting, inspecting, filtering, and querying CSV data files.

- **Primary Link:** [https://github.com/wireservice/csvkit](https://github.com/wireservice/csvkit)
- **Setup & Use Commands:**
  ```bash
  # Generate summary statistics for every column in a CSV
  csvstat data.csv

  # Pretty-print formatted CSV table in terminal
  csvlook data.csv | head -n 20

  # Run SQL queries directly on CSV files
  csvsql --query "SELECT name, age FROM data WHERE age > 30" data.csv > filtered.csv
  ```
- **Limitations:**
  - Pure Python CLI utilities operate slower on multi-gigabyte files compared to native C++/Rust tools like DuckDB or Polars.
  - `csvsql` loads entire CSV datasets into an in-memory SQLite database before executing queries.
- **Test Case:**
  - *Input:* A CSV file with 5 columns.
  - *Command:* `csvstat --count data.csv`
  - *Verification:* Returns exact integer count matching the number of data rows.

---

### SQLite & DuckDB MCP Options
Model Context Protocol servers that grant AI agents structured, safe access to local analytical databases and tabular files.

- **Primary Links:**
  - SQLite MCP: [https://github.com/modelcontextprotocol/servers/tree/main/src/sqlite](https://github.com/modelcontextprotocol/servers/tree/main/src/sqlite)
  - DuckDB MCP: [https://github.com/boettiger-lab/mcp-server-duckdb](https://github.com/boettiger-lab/mcp-server-duckdb)
- **Setup & Use Commands:**
  ```json
  // claude_desktop_config.json snippet
  {
    "mcpServers": {
      "sqlite": {
        "command": "uvx",
        "args": ["mcp-server-sqlite", "--db-path", "./analytics.db"]
      },
      "duckdb": {
        "command": "uvx",
        "args": ["mcp-server-duckdb", "--db-path", "./warehouse.duckdb"]
      }
    }
  }
  ```
  ```json
  // MCP Tool Call Example (read_query)
  {
    "name": "read_query",
    "arguments": {
      "query": "SELECT table_name FROM information_schema.tables;"
    }
  }
  ```
- **Limitations:**
  - Read-only execution flags should be enforced when granting AI agents database access to prevent accidental table modifications or drops.
  - Query result truncation is necessary for wide tables to prevent context window overflow.
- **Test Case:**
  - *Input:* Issue `read_query` tool call against `analytics.db` for `SELECT 1 + 1 AS result;`.
  - *Verification:* Tool returns JSON response `[{"result": 2}]`.

---

## 4. Charts, Diagrams & Data Visualization

### Mermaid CLI
Command-line interface for Mermaid.js, converting plain-text chart definitions (flowcharts, sequence diagrams, pie charts, Gantt charts) into SVG or PNG graphics.

- **Primary Link:** [https://github.com/mermaid-js/mermaid-cli](https://github.com/mermaid-js/mermaid-cli)
- **Setup & Use Commands:**
  ```bash
  # Compile a Mermaid markdown file to PNG
  mmdc -i diagram.mmd -o diagram.png

  # Export with transparent background and custom width
  mmdc -i chart.mmd -o chart.svg -w 1200 -b transparent
  ```
  *Sample `chart.mmd` file:*
  ```text
  pie title Q4 Revenue Split
      "Product A" : 45
      "Product B" : 30
      "Services"  : 25
  ```
- **Limitations:**
  - Requires headless Chrome (Puppeteer) runtime for server-side rasterization to PNG.
  - Granular control over element styling, fonts, and exact pixel layout is limited compared to traditional canvas graphics engines.
- **Test Case:**
  - *Input:* Create `sample.mmd` containing a valid `graph TD; A-->B;` structure.
  - *Command:* `mmdc -i sample.mmd -o sample.png`
  - *Verification:* Check that `sample.png` exists and file size is non-zero.

---

### Plotly.py & Seaborn
High-level Python visualization libraries for rendering interactive web graphics (Plotly) and statistical visualizations (Seaborn).

- **Primary Link:** [https://github.com/plotly/plotly.py](https://github.com/plotly/plotly.py)
- **Setup & Use Commands:**
  ```python
  # Generate interactive HTML chart or static PNG with Plotly
  import plotly.express as px

  df = px.data.iris()
  fig = px.scatter(df, x="sepal_width", y="sepal_length", color="species")

  # Save as standalone interactive HTML file
  fig.write_html("iris_scatter.html")

  # Export static image (requires kaleido)
  fig.write_image("iris_scatter.png")
  ```
- **Limitations:**
  - Exporting static PNG/JPEG images via `fig.write_image` requires `kaleido` background dependency.
  - Interactive HTML bundles contain embedded JS code and can grow to several megabytes for dense scatter plots.
- **Test Case:**
  - *Input:* Script creating a simple bar chart.
  - *Execution:* Run script to produce `chart.html`.
  - *Verification:* Open `chart.html` and verify the file contains Plotly JS payload and JSON plot specification.

---

### Graphviz
Graph visualization software that uses the DOT language to represent structural, network, and hierarchical diagrams.

- **Primary Link:** [https://github.com/graphviz/graphviz](https://github.com/graphviz/graphviz)
- **Setup & Use Commands:**
  ```bash
  # Compile DOT graph definition into PNG image
  dot -Tpng graph.dot -o graph.png

  # Render hierarchical network diagram in SVG format
  dot -Tsvg architecture.dot -o architecture.svg
  ```
  *Sample `graph.dot` file:*
  ```dot
  digraph G {
      node [shape=box];
      Client -> LoadBalancer;
      LoadBalancer -> WebServer1;
      LoadBalancer -> WebServer2;
      WebServer1 -> Database;
      WebServer2 -> Database;
  }
  ```
- **Limitations:**
  - Automatic layout engines (dot, neato, fdp) can produce cluttered node overlap on extremely dense graphs (>500 nodes) without manual weight parameters.
- **Test Case:**
  - *Input:* Create `tree.dot` with `digraph { A -> B; A -> C; }`.
  - *Command:* `dot -Tsvg tree.dot -o tree.svg`
  - *Verification:* Verify `tree.svg` contains valid XML tags `<svg>` and `<path>`.

---

### Chart & Visualization MCP Options
Model Context Protocol servers allowing LLMs to auto-generate chart specifications (Vega-Lite / Chart.js) and render images back to client applications.

- **Primary Link:** [https://github.com/modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers)
- **Setup & Use Commands:**
  ```json
  // MCP Tool Request Payload (generate_chart)
  {
    "name": "generate_chart",
    "arguments": {
      "type": "bar",
      "data": {
        "values": [
          {"category": "Q1", "value": 100},
          {"category": "Q2", "value": 150},
          {"category": "Q3", "value": 200}
        ]
      },
      "x_field": "category",
      "y_field": "value",
      "title": "Quarterly Performance"
    }
  }
  ```
- **Limitations:**
  - Interactive chart features (hover tooltips, zooming) are stripped when rendered down to static PNG images within LLM chat windows.
  - Visual output fidelity depends on server-side rendering library capabilities.
- **Test Case:**
  - *Input:* Send `generate_chart` tool request with 3 category points.
  - *Verification:* MCP server returns image content payload or valid Vega-Lite spec object.

---

## 5. Local Data Analysis & Notebook Environments

### Datasette
An open-source tool for exploring, inspecting, and publishing local SQLite databases and CSV files as interactive web applications and JSON APIs.

- **Primary Link:** [https://github.com/simonw/datasette](https://github.com/simonw/datasette)
- **Setup & Use Commands:**
  ```bash
  # Serve a local SQLite database interactively on port 8001
  datasette analytics.db -h 127.0.0.1 -p 8001

  # Serve CSV files by auto-converting them into an in-memory database
  datasette sales.csv employees.csv

  # Inspect database schema and metadata in JSON format
  datasette inspect analytics.db
  ```
- **Limitations:**
  - Native engine targets SQLite; querying non-SQLite data sources (like Parquet or PostgreSQL) requires plugins or preliminary conversion steps.
  - Default configuration limits max returned rows per page (default: 1,000 rows) to protect server performance.
- **Test Case:**
  - *Input:* A local SQLite database `test.db` with one table `users`.
  - *Command:* `datasette inspect test.db`
  - *Verification:* Output displays clean JSON object containing table schema and row counts.

---

### Marimo
A next-generation reactive Python notebook environment stored as pure, human-readable Python (`.py`) scripts that are git-friendly and fully reproducible.

- **Primary Link:** [https://github.com/marimo-team/marimo](https://github.com/marimo-team/marimo)
- **Setup & Use Commands:**
  ```bash
  # Launch interactive notebook editor in web browser
  marimo edit analysis.py

  # Execute reactive notebook as a standalone application
  marimo run analysis.py

  # Export notebook execution to static HTML report
  marimo export html analysis.py -o report.html
  ```
  *Sample `analysis.py` file:*
  ```python
  import marimo

  __generated_with = "0.1.0"
  app = marimo.App()


  @app.cell
  def __():
      import polars as pl

      return (pl,)


  @app.cell
  def __(pl):
      df = pl.DataFrame({"x": [1, 2, 3], "y": [4, 5, 6]})
      df
      return (df,)


  if __name__ == "__main__":
      app.run()
  ```
- **Limitations:**
  - Reactive variable binding model prevents variable re-definition or mutations across different cells.
  - Existing Jupyter `.ipynb` notebooks must be converted using `marimo convert notebook.ipynb`.
- **Test Case:**
  - *Input:* A valid `marimo` Python notebook script `app.py`.
  - *Command:* `marimo export html app.py -o app.html`
  - *Verification:* Check that `app.html` is generated successfully and contains rendered cell outputs.

---

### Jupyter nbconvert
Command-line utility for executing and converting Jupyter Notebook (`.ipynb`) files into HTML, PDF, Markdown, or executable Python scripts.

- **Primary Link:** [https://github.com/jupyter/nbconvert](https://github.com/jupyter/nbconvert)
- **Setup & Use Commands:**
  ```bash
  # Execute notebook cells sequentially and save output back to notebook
  jupyter nbconvert --to notebook --execute --inplace model_training.ipynb

  # Execute notebook and export as HTML report
  jupyter nbconvert --to html --execute report.ipynb

  # Extract notebook cells into plain Markdown file
  jupyter nbconvert --to markdown research.ipynb
  ```
- **Limitations:**
  - Execution stops immediately if a notebook cell raises an unhandled exception, unless `--allow-errors` flag is explicitly set.
  - Converting directly to PDF requires LaTeX or Chromium installation.
- **Test Case:**
  - *Input:* A simple notebook `test.ipynb` printing `Hello World`.
  - *Command:* `jupyter nbconvert --to markdown test.ipynb`
  - *Verification:* Output `test.md` contains markdown code blocks with cell code and stdout text.

---

### Local Filesystem & Execution MCP Options
Model Context Protocol servers that provide secure, sandboxed filesystem access and local Python/Bash code execution capabilities for data analysis.

- **Primary Link:** [https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem](https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem)
- **Setup & Use Commands:**
  ```json
  // claude_desktop_config.json snippet
  {
    "mcpServers": {
      "filesystem": {
        "command": "npx",
        "args": [
          "-y",
          "@modelcontextprotocol/server-filesystem",
          "/Users/username/data_workspace"
        ]
      }
    }
  }
  ```
  ```json
  // MCP Tool Call Example (list_directory)
  {
    "name": "list_directory",
    "arguments": {
      "path": "/Users/username/data_workspace"
    }
  }
  ```
- **Limitations:**
  - File operations are strictly locked inside explicitly permitted directory paths provided at startup.
  - Large binary file reads are restricted to prevent memory exhaustion inside the host process.
- **Test Case:**
  - *Input:* Issue `list_directory` tool call to allowed sandbox folder.
  - *Verification:* Tool returns array of file objects detailing file names, sizes, and timestamps.

---

## Recommended Multi-Tool Pipelines

```
┌─────────────────┐       ┌─────────────────┐       ┌─────────────────┐       ┌─────────────────┐
│ Raw Document /  │  ───> │ Docling /       │  ───> │ DuckDB /        │  ───> │ Plotly /        │
│ PDF Files       │       │ MarkItDown      │       │ Polars          │       │ Mermaid         │
└─────────────────┘       └─────────────────┘       └─────────────────┘       └─────────────────┘
  (PDF, DOCX, CSV)         (Extract Markdown/        (Query & Aggregation      (Render Charts &   
                            Tabular Data)             Engine)                  Visual Reports)   
```

1. **Document Ingestion & Preparation Pipeline:**
   - Use **Docling** or **MarkItDown** to parse incoming PDFs, Word documents, or spreadsheets into structured Markdown.
2. **Analytical Data Querying Pipeline:**
   - Ingest cleaned tabular outputs into **DuckDB** or **Polars** to perform high-performance SQL analytics and aggregations over CSV or Parquet files.
3. **Visualization & Reporting Pipeline:**
   - Pass aggregated summary statistics into **Plotly** for interactive charts, **Mermaid** for process flow diagrams, or **Datasette** / **Marimo** for interactive exploration.
