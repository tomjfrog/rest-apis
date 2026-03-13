# Process and Observations: AppTrust REST API OpenAPI Spec

This document captures the process used to create the AppTrust OpenAPI spec from the PDF documentation, along with observations and caveats encountered.

## Process

### 1. PDF Parsing

- **Direct Read:** The Read tool could not handle the PDF directly due to size (2.3M+ characters) and format limits.
- **Text Extraction:** Used `pypdf` (Python) to extract text from the PDF. Extraction worked well; the document structure was preserved.
- **Document:** 120-page PDF, "JFrog REST APIs - AppTrust REST APIs", exported from Fluid Topics (Chrome/PDF export).

### 2. Endpoint Discovery

- Endpoints were identified by searching for `Usage:` lines containing HTTP methods and URLs.
- APIs span three base paths:
  - `/apptrust/api/v1/` — Applications, Application Versions, Bound Packages, Activity Log
  - `/unifiedpolicy/api/v1/` — Policies, Templates, Evaluations, Rules
  - `/access/api/v2/` — Stages & Lifecycles

### 3. OpenAPI Spec Creation

- Followed the structure and style of the existing `builds-api.openapi.yaml`.
- Created schemas for request/response bodies from parameter tables and sample JSON in the PDF.
- Used shared components for path parameters and reusable schemas.

## Observations

### Document Inconsistencies

1. **Update Application path:** The Usage section said `PATCH https://{{artifactory-host}}/apptrust/v1/applications/{application_key}` (missing `api`).
   - **Resolution:** Used `/apptrust/api/v1/` for consistency with other endpoints.

2. **Get Application Versions method:** The Usage section said `POST` but the sample request used `GET`.
   - **Resolution:** Used `GET` as the sample request indicated; "Get" operations are typically GET.

3. **Bind Package Version path:** Usage said `/applications/{application_key}/packages` but the sample request used `/applications/{application_key}/package-versions`.
   - **Resolution:** Used `/packages` per the Usage section.

4. **Get Application Package Bindings:** Sample request used `access/api/v1/applications/.../packages` while Usage said `apptrust/api/v1/applications/.../packages`.
   - **Resolution:** Used `apptrust` per the Usage section.

### Technical Notes

- **Package names with colons:** Maven package names (e.g., `org.apache.tomcat:catalina`) may require URL encoding for the colon (`%3A`) in path parameters.
- **Unbind Package Version:** The version is a path parameter: `/packages/{type}/{name}/{version}`. The DELETE request has no body.
- **Get Application Version Content:** Has its own path: `/versions/{version}/content`, not `/versions/{version}`.

### PDF Limitations

- **Binary format:** PDFs store text in compressed streams; `strings` and raw reads do not yield usable API documentation.
- **Dependency:** Required `pypdf` (or similar) for reliable text extraction. No system tools (`pdftotext`, `mutool`) were available by default.
- **Size:** The 100,000-character read limit per request meant the full PDF could not be read in one go; extraction was done via a script.

### API Coverage

The spec covers all endpoints documented in the PDF:

| Section | Endpoints |
|---------|-----------|
| Applications | 5 (Create, Get list, Get details, Update, Delete) |
| Application Versions | 10 (Create, Get list, Update, Delete, Get content, Promote, Release, Rollback, Get promotions, Get promotion details) |
| Lifecycle Policies | 5 (Create, Get, Get list, Update, Delete) |
| Bound Packages | 4 (Bind, Get bindings, Get versions, Unbind) |
| Stages & Lifecycles | 7 (Create stage, Update stage, Get stages, Get stage details, Delete stage, Get lifecycle, Update lifecycle) |
| Activity Log | 1 |
| Templates | 5 (Create, Get, List, Update, Delete) |
| Evaluations | 1 |
| Rules | 5 (Create, Get, List, Update, Delete) |

## Recommendations

1. **Verify against live API:** If possible, validate paths and parameters against the actual JFrog platform.
2. **Authentication:** The spec does not define security schemes; add `securitySchemes` if needed (e.g., Bearer token, Basic auth).
3. **Examples:** Consider adding more `example` values to schemas for common use cases.
4. **Source format:** For future documentation, prefer machine-readable formats (OpenAPI, JSON Schema) over PDF to avoid parsing issues.

---

## Process: All Platform REST APIs (954 pages)

### 1. Endpoint Inventory

- **Source:** `All Platform REST APIs.pdf` (954 pages, ~20 MB).
- **Method:** Full PDF text extracted to `/tmp/all-platform-extract.txt` via pypdf; regex used to find `Usage:` lines with HTTP methods (GET, POST, PUT, PATCH, DELETE).
- **Output:** `ENDPOINT_INVENTORY.csv` and [ENDPOINT_INDEX.md](ENDPOINT_INDEX.md).
- **Result:** 720 unique endpoints.

### 2. Gap Analysis

- **Method:** Compared inventory against existing specs (`builds-api.openapi.yaml`, `artifacts-and-storage-api.openapi.yaml`, `apptrust-api.openapi.yaml`).
- **Matching:** Path normalization (replacing `{param}` with `{}`) for structure comparison; paths with `/artifactory/api/...` matched against artifact paths under server `/artifactory`.
- **Output:** `GAP_ANALYSIS.csv` and `GAP_ANALYSIS.md`.
- **Result:** 615 gaps.

### 3. Category Assignment

- Endpoints grouped by category for one spec per category:
  - **access-*** (projects, identity, security, permissions, integrations, system, lifecycle)
  - **artifactory-*** (repos, security, system, archive, cleanup, search, artifacts, storage, replication, other)
  - **lifecycle-release-bundles**, **distribution**, **mc**, **xray**, **worker**, **event**, **jfconnect**, **bridge**, **evidence**, **onemodel-graphql**

### 4. Spec Generation

- **Method:** Python script read `GAP_ANALYSIS.csv`, grouped by category, and generated OpenAPI 3.0.3 specs for each.
- **Template:** Followed `builds-api.openapi.yaml` (server variables, tags, path parameters, standard responses).
- **Path handling:** Normalized paths (e.g. `<param>` → `{param}`); extracted path parameters for path segments.
- **Server URLs:** Artifactory paths use full paths (`/artifactory/api/...`) with server root; access/lifecycle/distribution use root server.
- **Output:** 28 new `*-api.openapi.yaml` files.

### 5. Fixes Applied

- **Server URLs:** Artifactory category specs had paths starting with `/artifactory/api/...` but server was `/artifactory`, producing double `/artifactory`. Updated to server root.
- **Malformed paths:** `distribution-api` had path `/distribution/api/v1/keys/{protocol::` (truncated). Corrected to `{protocol}`.
- **AppTrust spec:** Generator overwrote it with a minimal 2-endpoint version. Restored full spec via subagent.

## Results

| Deliverable | Description |
|-------------|-------------|
| `ENDPOINT_INVENTORY.csv` | 720 endpoints (method, path, page, api) |
| [ENDPOINT_INDEX.md](ENDPOINT_INDEX.md) | Summary by API and full endpoint index |
| `GAP_ANALYSIS.csv` | 615 gaps (method, path, page, api, category) |
| `GAP_ANALYSIS.md` | Summary table and full gap list by category |
| 28 new OpenAPI specs | One per category |

**Specs created:** artifactory-repos, artifactory-security, artifactory-system, artifactory-archive, artifactory-cleanup, artifactory-search, artifactory-artifacts, artifactory-storage, artifactory-other, artifactory-replication, access-identity, access-projects, access-security, access-permissions, access-integrations, access-system, access-lifecycle, lifecycle-release-bundles, distribution, mc, xray, worker, event, jfconnect, bridge, evidence, onemodel-graphql.

---

## Process: Xray REST APIs Complete (xray-rest-apis-complete.pdf, 265 pages)

### 1. Text Extraction

- **Source:** `xray-rest-apis-complete.pdf` (~7 MB, 265 pages).
- **Method:** `pypdf` extracted text to `xray-extract.txt`; regex matched `Usage: METHOD /path` lines.
- **Output:** 172 raw matches, 166 unique endpoints after normalization.

### 2. Path Normalization

- `/api/v1/` and `/api/v2/` without service prefix → prefixed with `/xray`
- `{id:.*}` (regex-style params) → `{id}`
- Malformed `{name}[` → `{name}`

### 3. Spec Generation

- **Method:** Python script (`scripts/generate_xray_spec.py`) reads `XRAY_ENDPOINT_INVENTORY.csv`, groups by path, generates OpenAPI 3.0.3.
- **Template:** Same structure as `xray-api.openapi.yaml` (server, tags, path params, standard responses).
- **Output:** `xray-api.openapi.yaml` (replaces previous minimal curation-only spec with full 166-endpoint spec).

### 4. Validation

- All 166 endpoints pass `openapi-spec-validator`.
