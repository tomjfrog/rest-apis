#!/usr/bin/env python3
"""
Validate all OpenAPI specs for syntax and structure.

Usage:
  python scripts/validate_specs.py [spec_path...]
  python scripts/validate_specs.py                    # all *.openapi.yaml in cwd
  python scripts/validate_specs.py artifactory-repos-api.openapi.yaml
"""

import sys
from pathlib import Path

try:
    from openapi_spec_validator import validate
    from openapi_spec_validator.readers import read_from_filename
except ImportError:
    print("Install: pip install openapi-spec-validator", file=sys.stderr)
    sys.exit(1)


def validate_file(path: Path) -> list[str]:
    """Validate a single spec file. Returns list of error messages."""
    errors = []
    try:
        spec, _ = read_from_filename(str(path))
        validate(spec)
    except Exception as e:
        errors.append(str(e))
    return errors


def main():
    root = Path(__file__).resolve().parent.parent

    if len(sys.argv) > 1:
        paths = [Path(p) for p in sys.argv[1:] if Path(p).exists()]
        if not paths:
            paths = [root / p for p in sys.argv[1:] if (root / p).exists()]
    else:
        paths = sorted(root.glob("*.openapi.yaml"))

    if not paths:
        print("No spec files found.", file=sys.stderr)
        sys.exit(1)

    failed = 0
    for path in paths:
        rel = path.relative_to(root) if path.is_relative_to(root) else path
        errs = validate_file(path)
        if errs:
            failed += 1
            print(f"FAIL {rel}")
            for e in errs:
                print(f"  {e}")
        else:
            print(f"OK   {rel}")

    print(f"\n{len(paths) - failed}/{len(paths)} passed")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
