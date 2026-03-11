#!/usr/bin/env python3
"""
Smoke test OpenAPI spec endpoints - verify they exist and return expected status codes.

Usage:
  export JFROG_URL="https://your-instance.jfrog.io"
  export JFROG_ACCESS_TOKEN="your-bearer-token"
  python scripts/smoke_test.py artifactory-repos-api.openapi.yaml

Options:
  --methods GET,POST     Only test these methods (default: GET only for safety)
  --limit N              Max endpoints to test (default: 50)
  --dry-run              Print URLs without making requests
"""

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

try:
    import yaml
except ImportError:
    print("Install: pip install pyyaml", file=sys.stderr)
    sys.exit(1)

# Default placeholder values for path params (override via env)
DEFAULT_PARAMS = {
    "repokey": "test-repo",
    "repo_key": "test-repo",
    "reponame": "test-repo",
    "repo_name": "test-repo",
    "localreponame": "test-repo",
    "remotereponame": "test-repo",
    "repositorykey": "test-repo",
    "bundle-name": "test-bundle",
    "bundle-version": "1.0",
    "bundle_name": "test-bundle",
    "bundle_version": "1.0",
    "ldap_setting_key": "default",
    "ldap_group_setting_name": "default",
    "server_name": "default",
    "policykey": "test-policy",
    "policy_key": "test-policy",
    "username": "admin",
    "alias-name": "test",
    "condition_id": "test",
    "key": "test",
    "workerkey": "test",
    "worker_key": "test",
    "gemname": "test",
    "reponame": "test-repo",
    "remotereponame": "test-repo",
    "itempath": "test",
    "item_path": "test",
    "name": "test",
    "version": "1.0",
    "package": "test",
    "repository": "test-repo",
    "user": "test",
    "module": "test",
}


def load_spec(path: Path) -> dict:
    """Load OpenAPI spec from file."""
    with open(path) as f:
        return yaml.safe_load(f)


def resolve_server_url(spec: dict, base_url: str) -> str:
    """Resolve server URL. Uses base_url from env as the server root."""
    return base_url.rstrip("/")


def substitute_path_params(path: str, operation: dict, params: dict) -> str | None:
    """Substitute {param} in path. Returns None if substitution fails."""
    result = path
    param_names = set()

    # Find all {param} in path
    for m in re.finditer(r"\{([^}]+)\}", path):
        param_names.add(m.group(1))

    # Also check operation parameters
    for p in operation.get("parameters", []):
        if p.get("in") == "path":
            param_names.add(p.get("name", ""))

    for name in param_names:
        key = name.lower().replace("-", "_").replace(".", "_")
        # Try exact match, then normalized
        value = params.get(name) or params.get(key) or DEFAULT_PARAMS.get(key) or DEFAULT_PARAMS.get(name.lower())
        if value is None:
            return None  # Cannot substitute
        result = result.replace("{" + name + "}", str(value))

    # Handle malformed paths like <REPO_NAME
    if "{" in result or "<" in result:
        return None
    return result


def collect_operations(spec: dict, methods: set[str]) -> list[tuple[str, str, dict]]:
    """Yield (path, method, operation) for each matching operation."""
    paths = spec.get("paths", {})
    for path, path_item in paths.items():
        for method in ("get", "post", "put", "patch", "delete"):
            if method not in methods:
                continue
            op = path_item.get(method)
            if op:
                yield path, method.upper(), op


def load_test_config(config_path: Path | None) -> dict:
    """Load param overrides from test_config.yaml. Returns normalized dict."""
    params = {}
    if config_path and config_path.exists():
        with open(config_path) as f:
            cfg = yaml.safe_load(f) or {}
        # Map config keys to param names (e.g. repo_key -> repokey, repo_key, etc.)
        mapping = {
            "repo_key": ["repokey", "repo_key", "reponame", "repo_name", "localreponame", "remotereponame", "repositorykey", "repository"],
            "remote_repo_key": ["remotereponame", "remoterepositorykey"],
            "repo_name": ["reponame", "repo_name"],
            "artifact_path": ["itempath", "item_path", "artifactpath", "path", "file_path", "filepath", "folder_path", "srcpath", "repopath"],
            "package_name": ["name", "package", "gemname", "gem_name", "modulename"],
            "package_version": ["version", "bundle_version", "bundle-version", "rb_version", "rb-version"],
            "release_bundle_name": ["bundle_name", "bundle-name", "rb_name", "rb-name", "release_bundle_name"],
            "release_bundle_version": ["bundle_version", "bundle-version", "rb_version", "rb-version"],
            "build_name": ["buildname"],
            "build_number": ["buildnumber"],
            "username": ["username", "username"],
            "permission_target_name": ["permissiontargetname"],
            "group_name": ["groupname", "group_name"],
            "policy_key": ["policykey", "policy_key", "policyid"],
            "project_key": ["project_key", "projectkey"],
            "worker_key": ["workerkey", "worker_key"],
            "alias_name": ["alias_name", "alias-name"],
        }
        for cfg_key, param_keys in mapping.items():
            val = cfg.get(cfg_key)
            if val:
                for pk in param_keys:
                    params[pk] = str(val)
    return params


def smoke_test(
    spec_path: Path,
    base_url: str,
    token: str,
    methods: set[str],
    limit: int,
    dry_run: bool,
    config_path: Path | None = None,
) -> dict:
    """Run smoke tests. Returns results dict."""
    spec = load_spec(spec_path)
    server_url = resolve_server_url(spec, base_url)
    params = {k.lower(): v for k, v in DEFAULT_PARAMS.items()}
    params.update(load_test_config(config_path))
    repo = os.environ.get("JFROG_TEST_REPO_KEY")
    if repo:
        for k in ["repokey", "repo_key", "reponame", "repo_name", "localreponame", "repository"]:
            params[k] = repo

    results = {"passed": 0, "failed": 0, "skipped": 0, "errors": []}
    tested = 0

    for path, method, op in collect_operations(spec, methods):
        if limit and tested >= limit:
            results["skipped"] += 1
            continue

        resolved = substitute_path_params(path, op, params)
        if not resolved:
            results["skipped"] += 1
            continue

        url = server_url + resolved
        tested += 1

        if dry_run:
            print(f"  {method} {url}")
            results["passed"] += 1
            continue

        try:
            req = urllib.request.Request(
                url,
                method=method,
                headers={
                    "Accept": "application/json",
                    "Authorization": f"Bearer {token}",
                },
            )
            if method in ("POST", "PUT", "PATCH"):
                req.add_header("Content-Type", "application/json")
                req.data = b"{}"

            with urllib.request.urlopen(req, timeout=10) as resp:
                status = resp.getcode()
                if 200 <= status < 400:
                    results["passed"] += 1
                    print(f"  OK   {status} {method} {resolved[:60]}...")
                else:
                    results["failed"] += 1
                    results["errors"].append(f"{method} {resolved}: {status}")
                    print(f"  FAIL {status} {method} {resolved[:60]}...")
        except urllib.error.HTTPError as e:
            status = e.code
            if status in (401, 403):
                results["passed"] += 1
                print(f"  OK   {status} (auth) {method} {resolved[:60]}...")
            elif status == 404:
                results["failed"] += 1
                results["errors"].append(f"{method} {resolved}: 404 Not Found")
                print(f"  FAIL 404 {method} {resolved[:60]}...")
            else:
                results["failed"] += 1
                results["errors"].append(f"{method} {resolved}: {status}")
                print(f"  FAIL {status} {method} {resolved[:60]}...")
        except Exception as e:
            results["failed"] += 1
            results["errors"].append(f"{method} {resolved}: {e}")
            print(f"  ERR  {method} {resolved[:60]}... {e}")

    return results


def main():
    ap = argparse.ArgumentParser(description="Smoke test OpenAPI spec endpoints")
    ap.add_argument("spec", nargs="*", help="Spec file(s); default: artifactory-repos")
    ap.add_argument("--methods", default="GET", help="Comma-separated methods (default: GET)")
    ap.add_argument("--limit", type=int, default=50, help="Max endpoints per spec (0=no limit)")
    ap.add_argument("--dry-run", action="store_true", help="Print URLs only")
    ap.add_argument("--config", default="test_config.yaml", help="Test config YAML")
    ap.add_argument("--all-specs", action="store_true", help="Test all *.openapi.yaml")
    args = ap.parse_args()

    base_url = os.environ.get("JFROG_URL", "").rstrip("/")
    token = os.environ.get("JFROG_ACCESS_TOKEN", "")

    if not base_url or not token:
        print("Set JFROG_URL and JFROG_ACCESS_TOKEN", file=sys.stderr)
        sys.exit(1)

    root = Path(__file__).resolve().parent.parent
    config_path = root / args.config if not Path(args.config).is_absolute() else Path(args.config)

    if args.all_specs:
        spec_paths = sorted(root.glob("*.openapi.yaml"))
    elif args.spec:
        spec_paths = [root / s if not Path(s).is_absolute() else Path(s) for s in args.spec]
    else:
        spec_paths = [root / "artifactory-repos-api.openapi.yaml"]

    spec_paths = [p for p in spec_paths if p.exists()]
    if not spec_paths:
        print("No spec files found.", file=sys.stderr)
        sys.exit(1)

    methods = {m.strip().lower() for m in args.methods.split(",")}
    total_passed, total_failed = 0, 0

    for spec_path in spec_paths:
        print(f"\n{'='*60}")
        print(f"Smoke testing {spec_path.name} (limit={args.limit or 'none'}, methods={methods})")
        if config_path.exists():
            print(f"Config: {config_path}")
        print(f"Base URL: {base_url}\n")

        results = smoke_test(spec_path, base_url, token, methods, args.limit, args.dry_run, config_path)
        total_passed += results["passed"]
        total_failed += results["failed"]

        print(f"Results: {results['passed']} passed, {results['failed']} failed, {results['skipped']} skipped")
        if results["errors"]:
            for e in results["errors"][:5]:
                print(f"  {e}")
            if len(results["errors"]) > 5:
                print(f"  ... and {len(results['errors']) - 5} more")

    if len(spec_paths) > 1:
        print(f"\n{'='*60}")
        print(f"TOTAL: {total_passed} passed, {total_failed} failed")

    sys.exit(1 if total_failed else 0)


if __name__ == "__main__":
    main()
