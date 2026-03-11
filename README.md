# JFrog REST APIs — OpenAPI Specifications

This repository contains OpenAPI 3.0 specifications for JFrog platform REST APIs, derived from the official PDF documentation (All Platform REST APIs, AppTrust REST APIs, and related sources).

## Quick Links

| Document | Description |
|----------|--------------|
| **[Endpoint Index](ENDPOINT_INDEX.md)** | Full inventory of 720 unique endpoints extracted from All Platform REST APIs.pdf, with summary by API and method/path tables |
| [Gap Analysis](GAP_ANALYSIS.md) | Endpoints not yet covered by specs; recommended new specs by category |
| [Process and Observations](PROCESS_AND_OBSERVATIONS.md) | How specs were created from PDFs; AppTrust and All Platform workflows; caveats and resolutions |
| [PDF Parsing](PARSING.md) | Python-based extraction approach (pypdf, regex); phases for AppTrust and All Platform PDFs |
| [One Model GraphQL](ONEMODEL_GRAPHQL.md) | One Model GraphQL API reference (parsed from jfrog-onemodel.pdf); introspection disabled |
| [Smoke Test Values](SMOKE_TEST_VALUES_NEEDED.md) | Values needed from your JFrog instance to run smoke tests (repo keys, build names, etc.) |
| [Scripts](scripts/README.md) | Static validation (`validate_specs.py`) and smoke testing (`smoke_test.py`) |

## OpenAPI Specs

Specs are split by domain (access, artifactory, distribution, lifecycle, etc.):

- `access-*-api.openapi.yaml` — Identity, projects, security, permissions, integrations, system, lifecycle
- `artifactory-*-api.openapi.yaml` — Repos, security, system, archive, cleanup, search, artifacts, storage, replication
- `distribution-api.openapi.yaml`, `lifecycle-release-bundles-api.openapi.yaml`
- `mc-api.openapi.yaml`, `xray-api.openapi.yaml`, `worker-api.openapi.yaml`
- `event-api.openapi.yaml`, `jfconnect-api.openapi.yaml`, `evidence-api.openapi.yaml`
- `apptrust-api.openapi.yaml`, `onemodel-graphql-api.openapi.yaml`

**Validation:** All specs pass `openapi-spec-validator`. Run:

```bash
pip install openapi-spec-validator
python scripts/validate_specs.py
```

## Source Data

| File | Description |
|------|-------------|
| `ENDPOINT_INVENTORY.csv` | Raw endpoint list (method, path, page, api) |
| `GAP_ANALYSIS.csv` | Gaps by category (method, path, page, api) |
