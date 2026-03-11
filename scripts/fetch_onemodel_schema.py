#!/usr/bin/env python3
"""
Fetch JFrog GraphQL schema via introspection.

Usage:
  export JFROG_URL="https://your-instance.jfrog.io"
  export JFROG_ACCESS_TOKEN="your-bearer-token"
  python fetch_onemodel_schema.py

Or pass as arguments:
  python fetch_onemodel_schema.py <base_url> <token> [graphql_path] [output_file]

Examples:
  python fetch_onemodel_schema.py https://tomjfrog.jfrog.io token
  python fetch_onemodel_schema.py https://tomjfrog.jfrog.io token /ui/api/v1/catalog/api/v0/public/graphql catalog-schema.json
"""

import json
import os
import sys
import urllib.error
import urllib.request

# Full introspection query (standard GraphQL introspection)
INTROSPECTION_QUERY = """
query IntrospectionQuery {
  __schema {
    queryType { name }
    mutationType { name }
    subscriptionType { name }
    types {
      ...FullType
    }
  }
}
fragment FullType on __Type {
  kind
  name
  description
  fields(includeDeprecated: true) {
    name
    description
    args {
      name
      description
      type { ...TypeRef }
    }
    type { ...TypeRef }
    isDeprecated
    deprecationReason
  }
  inputFields {
    name
    description
    type { ...TypeRef }
  }
  interfaces {
    ...TypeRef
  }
  enumValues(includeDeprecated: true) {
    name
    description
    isDeprecated
    deprecationReason
  }
  possibleTypes {
    ...TypeRef
  }
}
fragment TypeRef on __Type {
  kind
  name
  ofType {
    kind
    name
    ofType {
      kind
      name
      ofType {
        kind
        name
      }
    }
  }
}
"""


def fetch_schema(url: str, token: str, base_url: str = "") -> dict:
    """Fetch GraphQL schema via introspection."""
    payload = json.dumps({"query": INTROSPECTION_QUERY}).encode("utf-8")

    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    # UI endpoints may require Origin/Referer
    if base_url and "/ui/" in url:
        headers["Origin"] = base_url
        headers["Referer"] = base_url + "/"

    req = urllib.request.Request(url, data=payload, method="POST", headers=headers)

    try:
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        body = e.read().decode() if e.fp else ""
        msg = f"HTTP {e.code} {e.reason} for {url}"
        if body:
            try:
                err = json.loads(body)
                msg += f"\nResponse: {json.dumps(err, indent=2)}"
            except json.JSONDecodeError:
                msg += f"\nResponse body: {body[:500]}"
        raise RuntimeError(msg)

    if "errors" in data:
        err = data["errors"][0]
        if err.get("extensions", {}).get("code") == "INTROSPECTION_DISABLED":
            raise RuntimeError(
                "Introspection is disabled on this JFrog instance. "
                "The schema cannot be fetched programmatically. "
                "Use ONEMODEL_GRAPHQL.md (parsed from jfrog-onemodel.pdf) for schema documentation."
            )
        raise RuntimeError(f"GraphQL errors: {json.dumps(data['errors'], indent=2)}")
    if "data" not in data:
        raise RuntimeError(f"Unexpected response: {data}")

    return data["data"]["__schema"]


def main():
    if len(sys.argv) >= 3:
        base_url = sys.argv[1].rstrip("/")
        token = sys.argv[2]
        graphql_path = sys.argv[3] if len(sys.argv) >= 4 else "/onemodel/api/v1/graphql"
        output_file = sys.argv[4] if len(sys.argv) >= 5 else "onemodel-schema.json"
    else:
        base_url = os.environ.get("JFROG_URL", "").rstrip("/")
        token = os.environ.get("JFROG_ACCESS_TOKEN")
        graphql_path = "/onemodel/api/v1/graphql"
        output_file = "onemodel-schema.json"

    if not base_url or not token:
        print(__doc__, file=sys.stderr)
        print("\nError: JFROG_URL and JFROG_ACCESS_TOKEN must be set.", file=sys.stderr)
        sys.exit(1)

    url = base_url + graphql_path
    schema = fetch_schema(url, token, base_url=base_url)

    # Output
    output_path = os.path.join(os.path.dirname(__file__), "..", output_file)
    with open(output_path, "w") as f:
        json.dump({"data": {"__schema": schema}}, f, indent=2)
    print(f"Schema written to {output_path}")

    # Print summary
    types = schema.get("types", [])
    query_type = schema.get("queryType", {}).get("name", "?")
    print(f"\nQuery type: {query_type}")
    print(f"Total types: {len(types)}")
    custom = [t for t in types if not t["name"].startswith("__")]
    print(f"Custom types: {len(custom)}")


if __name__ == "__main__":
    main()
