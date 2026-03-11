# Smoke Test — Values Needed From Your JFrog Instance

To run smoke tests across all API specs, we need real object identifiers from your JFrog platform. Please provide the following. You can reply in any format (e.g. "repo_key: my-generic-local") or fill in `test_config.yaml` (copy from `test_config.example.yaml`).

---

## Required (most endpoints use these)

| Value | Description | Example |
|-------|-------------|---------|
| **repo_key** | A local repository key that exists | `generic-local`, `alpha-maven-dev-local` |
| **artifact_path** | Path to an existing artifact (folder/file) | `path/to/file.jar` |
| **package_name** | Package name (for npm, pypi, maven, etc.) | `my-package` |
| **package_version** | Package version | `1.0.0` |

---

## Repositories

| Value | Description |
|-------|-------------|
| **remote_repo_key** | A remote repository key (if you have one) |
| **repo_name** | Same as repo_key for most tests |

---

## Release Bundles & Builds

| Value | Description |
|-------|-------------|
| **release_bundle_name** | Name of an existing release bundle |
| **release_bundle_version** | Version of that release bundle |
| **build_name** | Build name from build-info |
| **build_number** | Build number |

---

## Access / Identity

| Value | Description |
|-------|-------------|
| **username** | A username that exists (e.g. admin) |
| **permission_target_name** | Permission target name |
| **group_name** | Group name (e.g. readers) |

---

## Policies & Projects

| Value | Description |
|-------|-------------|
| **policy_key** | Cleanup/archive policy key |
| **project_key** | Project key (if using projects) |

---

## Optional (for specific API areas)

| Value | Description |
|-------|-------------|
| **worker_key** | Worker key (worker API) |
| **alias_name** | GPG/distribution alias |

---

## How to provide values

**Option 1:** Reply with the values (e.g. in chat).

**Option 2:** Create `test_config.yaml` in the project root:

```yaml
repo_key: "your-repo-key"
artifact_path: "path/to/artifact"
package_name: "your-package"
package_version: "1.0.0"
# ... add others as needed
```

**Option 3:** Set `JFROG_TEST_REPO_KEY` env var for repo-only tests.

Then run:

```bash
export JFROG_URL="https://tomjfrog.jfrog.io"
export JFROG_ACCESS_TOKEN="your-token"
python scripts/smoke_test.py --all-specs --limit 0
```
