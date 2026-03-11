# API Validation Scripts

## Static validation

Validates OpenAPI spec syntax and structure.

```bash
pip install openapi-spec-validator
python scripts/validate_specs.py
```

Or validate specific specs:

```bash
python scripts/validate_specs.py artifactory-repos-api.openapi.yaml
```

## Smoke testing

Probes endpoints to verify they exist. Uses GET by default (safe).

```bash
export JFROG_URL="https://your-instance.jfrog.io"
export JFROG_ACCESS_TOKEN="your-token"
python scripts/smoke_test.py artifactory-repos-api.openapi.yaml
```

Options:

- `--methods GET,POST` — Test these methods (default: GET only)
- `--limit 50` — Max endpoints to test (default: 50)
- `--dry-run` — Print URLs without making requests

Optional: `JFROG_TEST_REPO_KEY` — Use this repo for path params (e.g. `alpha-maven-dev-local`)
