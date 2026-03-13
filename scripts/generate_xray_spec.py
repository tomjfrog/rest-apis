#!/usr/bin/env python3
"""
Generate OpenAPI spec for Xray REST APIs from XRAY_ENDPOINT_INVENTORY.csv.

Follows the process in PARSING.md and PROCESS_AND_OBSERVATIONS.md.
Uses the same structure as xray-api.openapi.yaml and other generated specs.

Usage:
  python scripts/generate_xray_spec.py
"""

import csv
import re
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "XRAY_ENDPOINT_INVENTORY.csv"
OUTPUT_PATH = ROOT / "xray-api.openapi.yaml"


def path_params(path: str) -> list[str]:
    """Extract path parameter names. Normalize {id:.*} -> id."""
    params = re.findall(r"\{([^}:]+)(?::[^}]*)?\}", path)
    return params


def path_for_openapi(path: str) -> str:
    """Normalize path for OpenAPI: {id:.*} -> {id}, remove trailing ["""
    path = re.sub(r"\{([^}:]+):[^}]*\}", r"{\1}", path)
    path = path.rstrip("[")
    return path


def op_id_from_path(method: str, path: str) -> str:
    """Generate unique operationId from method and path."""
    # Remove leading slash and path params, convert to camelCase
    parts = path.strip("/").split("/")
    tokens = []
    for p in parts:
        if p.startswith("{") and p.endswith("}"):
            tokens.append(p[1:-1].replace("-", "_").replace(".", "_"))
        else:
            tokens.append(p.replace("-", "_").replace(".", "_"))
    base = "".join(t.title() for t in tokens if t)
    method_lower = method.lower()
    op_id = method_lower + base
    # Sanitize
    op_id = re.sub(r"[^a-zA-Z0-9_]", "", op_id)
    if op_id[0].isdigit():
        op_id = "op" + op_id
    return op_id


def load_endpoints() -> list[dict]:
    """Load endpoints from CSV."""
    endpoints = []
    with open(CSV_PATH, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            path = path_for_openapi(row["path"].strip())
            page_str = str(row.get("page", "0")).strip()
            page = int(page_str) if page_str.isdigit() else 0
            if path and not path.startswith("?") and path != "/":
                endpoints.append({
                    "method": row["method"].upper(),
                    "path": path,
                    "page": page,
                })
    return endpoints


def build_paths(endpoints: list[dict]) -> dict:
    """Group endpoints by path and build OpenAPI paths object."""
    by_path = defaultdict(list)
    for ep in endpoints:
        by_path[ep["path"]].append(ep)

    paths = {}
    op_ids_seen = set()

    for path in sorted(by_path.keys()):
        ops = by_path[path]
        path_item = {}
        for ep in sorted(ops, key=lambda x: x["method"]):
            method = ep["method"].lower()
            base_op_id = op_id_from_path(ep["method"], path)
            op_id = base_op_id
            idx = 1
            while op_id in op_ids_seen:
                op_id = base_op_id + str(idx)
                idx += 1
            op_ids_seen.add(op_id)

            summary = f"{ep['method']} {path.split('/')[-1] or 'root'}"
            if "{" in summary:
                summary = ep["method"]

            op = {
                "operationId": op_id,
                "summary": summary,
                "description": f"Endpoint documented on page {ep['page']} of Xray REST APIs (xray-rest-apis-complete.pdf).",
                "tags": ["Xray"],
                "responses": {
                    "200": {"description": "Success"},
                    "400": {"description": "Bad Request"},
                    "401": {"description": "Bad Credentials"},
                    "403": {"description": "Permission Denied"},
                },
            }

            params = path_params(path)
            if params:
                op["parameters"] = []
                for p in params:
                    op["parameters"].append({
                        "name": p,
                        "in": "path",
                        "required": True,
                        "schema": {"type": "string"},
                    })

            path_item[method] = op
        paths[path] = path_item

    return paths


def yaml_dump_paths(paths: dict) -> str:
    """Emit paths as YAML (indented)."""
    lines = ["paths:"]
    for path, path_item in sorted(paths.items()):
        lines.append(f'  {path}:')
        for method, op in sorted(path_item.items()):
            lines.append(f"    {method}:")
            lines.append(f'      operationId: {op["operationId"]}')
            lines.append(f'      summary: {op["summary"]}')
            lines.append(f'      description: "{op["description"]}"')
            lines.append('      tags: [Xray]')
            if "parameters" in op:
                # Use param names that match path segments exactly
                path_param_names = re.findall(r"\{([^}]+)\}", path)
                lines.append("      parameters:")
                for i, p in enumerate(op["parameters"]):
                    pname = path_param_names[i] if i < len(path_param_names) else p["name"]
                    lines.append(f"        - name: {pname}")
                    lines.append("          in: path")
                    lines.append("          required: true")
                    lines.append("          schema:")
                    lines.append("            type: string")
            lines.append("      responses:")
            for code, desc in op["responses"].items():
                lines.append(f'        "{code}":')
                lines.append(f'          description: {desc["description"]}')
    return "\n".join(lines)


def ensure_param_names_match_path(path: str, params: list[dict]) -> list[dict]:
    """Fix param names to match path segments exactly."""
    path_segments = re.findall(r"\{([^}]+)\}", path)
    fixed = []
    for i, p in enumerate(params):
        if i < len(path_segments):
            p["name"] = path_segments[i]
        fixed.append(p)
    return fixed


def main():
    endpoints = load_endpoints()
    print(f"Loaded {len(endpoints)} endpoints")

    paths = build_paths(endpoints)

    spec = f'''openapi: 3.0.3
info:
  title: JFrog Xray REST APIs
  description: >
    REST APIs for JFrog Xray. Generated from xray-rest-apis-complete.pdf.
    Covers policies, watches, violations, reports, scans, integrations, and more.
  version: 1.0.0

servers:
  - url: "{{protocol}}://{{host}}:{{port}}"
    variables:
      protocol:
        default: https
        enum: [http, https]
      host:
        default: localhost
      port:
        default: "8082"

tags:
  - name: Xray
    description: JFrog Xray REST API endpoints

'''
    spec += yaml_dump_paths(paths)

    OUTPUT_PATH.write_text(spec, encoding="utf-8")
    print(f"Wrote {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
