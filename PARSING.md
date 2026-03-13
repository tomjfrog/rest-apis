# PDF Parsing: How Python Was Used to Scrape the REST API Documentation

This document details the Python-based approach used to extract REST API endpoint information from JFrog PDF documentation and generate OpenAPI specifications.

## Overview

Two PDF documents were processed:

| Document | Size | Pages | Purpose |
|----------|------|-------|---------|
| JFrog REST APIs - AppTrust REST APIs | ~2.3M chars | 120 | Single-spec creation (AppTrust) |
| All Platform REST APIs | ~20 MB | 954 | Full endpoint inventory and gap analysis |

PDFs could not be read directly due to binary format, size limits, and compressed text streams. Python with `pypdf` was used for text extraction, followed by regex-based parsing and downstream CSV/OpenAPI generation.

---

## Dependencies

- **pypdf** — Primary library for PDF text extraction. Alternatives such as `pdftotext` (poppler) or `mutool` (mupdf) were not available by default.
- **Python 3** — Used for extraction scripts and downstream processing.

Install:

```bash
pip install pypdf
```

---

## Phase 1: AppTrust PDF (120 pages)

### Source

- **File:** "JFrog REST APIs - AppTrust REST APIs"
- **Origin:** Exported from Fluid Topics (Chrome/PDF export)

### Extraction

1. **Text extraction:** `pypdf` was used to extract all text from the PDF. Document structure (paragraphs, line breaks) was preserved.
2. **Endpoint discovery:** Endpoints were identified by searching for lines containing `Usage:` followed by HTTP methods (GET, POST, PUT, PATCH, DELETE) and URLs.
3. **Manual refinement:** Schemas for request/response bodies were derived from parameter tables and sample JSON in the extracted text.

### Why a script?

- The Read tool had a ~100,000-character limit per request; the full PDF exceeded this.
- Extraction was done via a Python script to process the entire document in one pass.

---

## Phase 2: All Platform REST APIs (954 pages)

### Source

- **File:** `All Platform REST APIs.pdf`
- **Size:** ~20 MB, 954 pages

### Step 1: Full text extraction

Text was extracted to a plain-text file for regex processing:

```
PDF → pypdf → /tmp/all-platform-extract.txt
```

Example extraction logic:

```python
from pypdf import PdfReader

reader = PdfReader("All Platform REST APIs.pdf")
text_parts = []
for page_num, page in enumerate(reader.pages, start=1):
    text = page.extract_text()
    if text:
        text_parts.append(f"--- PAGE {page_num} ---\n{text}")
full_text = "\n".join(text_parts)

with open("/tmp/all-platform-extract.txt", "w") as f:
    f.write(full_text)
```

### Step 2: Endpoint extraction with regex

The PDF uses a consistent pattern for API usage:

```
Usage: METHOD https://{{host}}/path/to/endpoint
```

A regex was used to find lines containing `Usage:` followed by HTTP methods and paths:

```python
import re

# Pattern to match Usage: METHOD https://... or Usage: METHOD /path
# Captures: method (GET, POST, PUT, PATCH, DELETE), path
pattern = r"Usage:\s*(GET|POST|PUT|PATCH|DELETE)\s+(?:https?://[^\s]+)?([^\s]+)"

with open("/tmp/all-platform-extract.txt") as f:
    content = f.read()

# Split by page markers to retain page numbers
pages = re.split(r"--- PAGE (\d+) ---", content)
# ... iterate and extract (method, path, page) for each match
```

Path normalization applied:

- Strip host/URL prefix to keep only the path (e.g. `/artifactory/api/...`)
- Preserve path parameters in `{param}` or `<param>` form
- Deduplicate to produce 720 unique endpoints

### Step 3: Output — endpoint inventory

**ENDPOINT_INVENTORY.csv** columns:

| Column | Description |
|--------|-------------|
| method | GET, POST, PUT, PATCH, DELETE |
| path | Normalized path (e.g. `/access/api/v1/environments`) |
| page | PDF page number |
| api | Inferred API/service (e.g. access, artifactory, distribution) |

**ENDPOINT_INVENTORY.md** — Human-readable summary with counts by API and full inventory tables.

---

## Step 4: Gap analysis (Python)

A Python script compared the endpoint inventory to existing OpenAPI specs:

- **Existing specs:** `builds-api.openapi.yaml`, `artifacts-and-storage-api.openapi.yaml`, `apptrust-api.openapi.yaml`
- **Matching logic:**
  - Path normalization: replace `{param}` with `{}` for structure comparison
  - Artifactory: paths like `/artifactory/api/...` matched against specs whose server is `/artifactory`
- **Output:** 615 endpoints not covered by existing specs

**GAP_ANALYSIS.csv** columns:

| Column | Description |
|--------|-------------|
| method | HTTP method |
| path | Normalized path |
| page | PDF page number |
| api | Inferred API |
| category | Assigned category for spec grouping |

---

## Step 5: Spec generation (Python)

A Python script read `GAP_ANALYSIS.csv` and generated OpenAPI 3.0.3 specs:

1. **Group by category** — Endpoints grouped into categories (e.g. `access-identity`, `artifactory-repos`).
2. **Path handling:**
   - Normalize `<param>` → `{param}`
   - Extract path parameters from path segments
3. **Template:** Followed `builds-api.openapi.yaml` (server variables, tags, path parameters, standard responses).
4. **Server URLs:** Artifactory paths use full paths with server root; access/lifecycle/distribution use root server.
5. **Output:** 28 new `*-api.openapi.yaml` files.

---

## PDF limitations

| Issue | Impact |
|-------|--------|
| **Binary format** | `strings` and raw file reads do not yield usable text; PDFs use compressed streams. |
| **Size** | Large PDFs exceed typical read limits; extraction must be done via script. |
| **No system tools** | `pdftotext` and `mutool` were not available; `pypdf` was required. |
| **Format dependency** | Parsing relies on consistent `Usage:` lines; layout changes could break the regex. |

---

## Output artifacts

| File | Description |
|------|-------------|
| `/tmp/all-platform-extract.txt` | Full extracted text (intermediate) |
| `ENDPOINT_INVENTORY.csv` | 720 endpoints (method, path, page, api) |
| `ENDPOINT_INVENTORY.md` | Summary and full inventory |
| `GAP_ANALYSIS.csv` | 615 gaps with category assignment |
| `GAP_ANALYSIS.md` | Summary and full gap list |
| 28 `*-api.openapi.yaml` | Generated OpenAPI specs |

---

## Reproducing the pipeline

To re-run a similar pipeline:

1. Install `pypdf`: `pip install pypdf`
2. Extract PDF text to a `.txt` file.
3. Run regex over the text to find `Usage:` lines with HTTP methods and paths.
4. Normalize paths, deduplicate, and assign API/category.
5. Compare against existing OpenAPI specs for gap analysis.
6. Generate new specs from the gap list using a template (e.g. `builds-api.openapi.yaml`).

For future documentation, prefer machine-readable formats (OpenAPI, JSON Schema) over PDF to avoid parsing and maintenance overhead.

---

## Phase 3: Xray REST APIs Complete (265 pages)

### Source

- **File:** `xray-rest-apis-complete.pdf`
- **Size:** ~7 MB, 265 pages
- **Origin:** JFrog Help Center (Fluid Topics)

### Process

1. **Text extraction:** `pypdf` extracted full text to `xray-extract.txt`.
2. **Endpoint discovery:** Regex matched `Usage: METHOD /path` lines (same pattern as Phase 2).
3. **Path normalization:**
   - `/api/v1/` → `/xray/api/v1/` (Xray service base)
   - `{param:.*}` → `{param}` (OpenAPI path params)
   - `<param>` → `{param}`
4. **Output:** `XRAY_ENDPOINT_INVENTORY.csv` (166 endpoints), `xray-api.openapi.yaml`.

### Scripts

- `scripts/extract_xray_endpoints.py` — Extract text and parse endpoints
- `scripts/generate_xray_spec.py` — Generate OpenAPI spec from CSV

### Endpoint coverage

| Prefix | Count |
|--------|-------|
| /xray | 157 |
| /artifactory | 5 |
| /dependencyGraph | 3 |
| /catalog | 1 |
