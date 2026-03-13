#!/usr/bin/env python3
"""
Extract REST API endpoints from xray-rest-apis-complete.pdf.

Follows the process in PARSING.md:
1. Extract text via pypdf
2. Find Usage: lines with HTTP methods and paths
3. Output CSV and optionally generate OpenAPI spec

Usage:
  python scripts/extract_xray_endpoints.py
"""

import re
import csv
from pathlib import Path

try:
    from pypdf import PdfReader
except ImportError:
    print("Install: pip install pypdf", __import__("sys").stderr)
    exit(1)

ROOT = Path(__file__).resolve().parent.parent
PDF_PATH = ROOT / "xray-rest-apis-complete.pdf"
EXTRACT_PATH = ROOT / "xray-extract.txt"
CSV_PATH = ROOT / "XRAY_ENDPOINT_INVENTORY.csv"

# Pattern: Usage: METHOD /path or Usage: METHOD https://host/path
# Captures method and path (path may include ?query=value)
USAGE_PATTERN = re.compile(
    r"Usage:\s*(GET|POST|PUT|PATCH|DELETE)\s+"
    r"(?:https?://[^\s]+/)?"
    r"([^\s]+)"
)


def extract_text() -> str:
    """Extract full text from PDF with page markers."""
    reader = PdfReader(str(PDF_PATH))
    parts = []
    for i, page in enumerate(reader.pages, start=1):
        text = page.extract_text()
        if text:
            parts.append(f"--- PAGE {i} ---\n{text}")
    return "\n".join(parts)


def normalize_path(path: str) -> str:
    """Normalize path: strip host, fix param syntax."""
    path = path.strip()
    # Strip query string for path matching
    if "?" in path:
        path = path.split("?")[0]
    # Replace <param> with {param}
    path = re.sub(r"<([^>]+)>", r"{\1}", path)
    # Fix {param name} -> {param-name}
    path = re.sub(
        r"\{([^}]+)\}",
        lambda m: "{" + m.group(1).replace(" ", "-") + "}",
        path,
    )
    # Fix malformed like import{
    path = re.sub(r"\{$", "", path).rstrip("[")
    # Ensure leading slash
    if path and not path.startswith("/"):
        path = "/" + path
    # Xray: /api/v1/ or /api/v2/ -> /xray/api/v1/ or /xray/api/v2/
    if path.startswith("/api/v1/") and "xray" not in path and "artifactory" not in path and "catalog" not in path:
        path = "/xray" + path
    if path.startswith("/api/v2/"):
        path = "/xray" + path
    return path


def extract_endpoints(text: str) -> list[dict]:
    """Extract (method, path, page) from extracted text."""
    seen = set()
    results = []
    pages = re.split(r"--- PAGE (\d+) ---", text)

    for i in range(1, len(pages), 2):
        page_num = int(pages[i])
        page_text = pages[i + 1] if i + 1 < len(pages) else ""
        for m in USAGE_PATTERN.finditer(page_text):
            method = m.group(1).upper()
            raw_path = m.group(2)
            path = normalize_path(raw_path)
            key = (method, path)
            if key not in seen:
                seen.add(key)
                results.append({"method": method, "path": path, "page": page_num})
    return sorted(results, key=lambda x: (x["path"], x["method"]))


def path_params(path: str) -> list[str]:
    """Extract path parameter names from path."""
    return re.findall(r"\{([^}]+)\}", path)


def main():
    if not PDF_PATH.exists():
        print(f"PDF not found: {PDF_PATH}", file=__import__("sys").stderr)
        exit(1)

    print("Extracting text from PDF...")
    text = extract_text()
    EXTRACT_PATH.write_text(text, encoding="utf-8")
    print(f"  Wrote {len(text):,} chars to {EXTRACT_PATH.name}")

    print("Parsing endpoints...")
    endpoints = extract_endpoints(text)
    print(f"  Found {len(endpoints)} unique endpoints")

    # Write CSV
    with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["method", "path", "page"])
        w.writeheader()
        w.writerows(endpoints)
    print(f"  Wrote {CSV_PATH.name}")

    return endpoints
