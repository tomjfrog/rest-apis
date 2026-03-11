# JFrog One Model GraphQL — Parsed from jfrog-onemodel.pdf

Parsed from `jfrog-onemodel.pdf` (18 pages). Source: JFrog REST APIs documentation (Fluid Topics).

**Note:** Introspection is disabled on the One Model GraphQL endpoint (`INTROSPECTION_DISABLED`). The schema cannot be fetched programmatically; this document is the authoritative reference.

---

## GraphQL Endpoint

| Method | Endpoint | Format |
|--------|----------|--------|
| **POST** | `<your-jfrog-domain>/onemodel/api/v1/graphql` | JSON |

**Example:**
```
POST https://johnf.jfrog.io/onemodel/api/v1/graphql
```

**curl example:**
```bash
curl --location -X POST \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token>" \
  https://johnf.jfrog.io/onemodel/api/v1/graphql \
  -d '{"query":"query { evidence { searchEvidence( first: 5, where: { hasSubjectWith: { repositoryKey: \"example-repo-local\" } } ) { totalCount } } }"}'
```

---

## Authentication

- **Required:** JFrog access bearer token, scoped to the content you are querying.
- **Token audience:** Must be configured as wildcard (`*@*`). See [Create Token](https://jfrog.com/help).
- **Permissions:** One Model GraphQL returns only data you have permission to view. For example, to query evidence for a project, you need read permissions for evidence on that project.
- **Scoped tokens:** See [Create Scoped Token](https://jfrog.com/help).

---

## Supported Domains

| Domain | Namespace | Description |
|--------|-----------|-------------|
| **Evidence** | `evidence` | Query and search evidence associated with artifacts |
| **Release Lifecycle Management** | `releaseBundleVersion` | Release Bundle v2 versions, artifacts, evidence |
| **AppTrust** (optional) | `applications` | Application versions with federated evidence |

**Version:** Available from Artifactory 7.104.1+.

---

## Request / Response Format

- **Request:** POST with JSON body. See [GraphQL Request Format](https://graphql.org/learn/serving-over-http/#post-request).
- **Response:** JSON. See [GraphQL Response Format](https://graphql.org/learn/serving-over-http/#response).

---

## Conventions and Patterns

### Namespaces and Queries

- Each domain maps to a **namespace** (root query field).
- Query naming:
  - `search...` — returns a list (can be empty)
  - `get...` — returns a single item (can be null)

### Pagination (Relay-style)

| Argument | Description |
|----------|-------------|
| `first` | Number of items per page |
| `after` | Cursor after which to fetch (for next page) |
| `last` | Backward pagination: items per page |
| `before` | Backward pagination: cursor before which to fetch |

- `first`/`after` and `last`/`before` are mutually exclusive.
- Use `pageInfo { hasNextPage, endCursor }` for next-page logic.

### Field Conventions

| Pattern | Meaning |
|---------|---------|
| `...At` (e.g. `createdAt`) | Timestamp (ISO 8601 UTC) |
| `...By` (e.g. `createdBy`) | Username who performed the action |

### Date Format Directive

```
@dateFormat(format: ISO8601_DATE_ONLY)   # e.g. 2024-11-05
@dateFormat(format: DD_MMM_YYYY)        # e.g. 05 Nov 2024
```

### Directives

| Directive | Meaning |
|-----------|---------|
| `@experimental` | New feature; may change in future releases |
| `@deprecated(reason: "...")` | Deprecated; will be removed |

---

## Evidence Schema

### Query Entry Point

```
evidence: EvidenceQueries!
```

### Evidence Queries

| Query | Parameters | Returns |
|-------|------------|---------|
| `getEvidenceById` | `id: String!` | Evidence or null |
| `getEvidence` | `repositoryKey: String!`, `path: String!`, `name: String!`, `sha256?: Sha256` | Evidence or null |
| `searchEvidence` | `where: EvidenceWhereInput!`, `first?: Int`, `after?: Cursor` | EvidenceConnection |

### Evidence Output Type

| Field | Type | Notes |
|-------|------|-------|
| id | String | Unique identifier |
| downloadPath | String | Path to download evidence |
| name | String | Evidence name |
| sha256 | Sha256 | SHA-256 hash |
| subject | EvidenceSubject | Associated subject (experimental) |
| repositoryKey | String | **DEPRECATED** — use subject.repositoryKey |
| predicateSlug | String | Predicate category (e.g. distribution) |
| predicateType | String | Predicate type |
| predicate | JSON | Predicate data |
| createdAt | Date | Creation timestamp |
| createdBy | String | Creator |
| verified | Boolean | Verification status |
| signingKey | EvidenceSigningKey | Signing key |
| providerId | String | Provider (jfrog, sonar, github, etc.) |
| stageName | String | Stage where evidence was created |

### EvidenceSubject

| Field | Type |
|-------|------|
| repositoryKey | String |
| fullPath | String |
| evidenceConnection | EvidenceConnection |

### Input Types (Evidence)

**EvidenceWhereInput:**
- `hasSubjectWith: EvidenceSubjectWhereInput!` (required)

**EvidenceSubjectWhereInput:**
- `repositoryKey: String!` (required)
- `path: String`, `name: String`, `sha256: Sha256` (optional)

**EvidenceSubjectToEvidenceWhereInput:**
- `predicateType`, `verified`, `createdBy`, `stageName`, `createdAfter`, `createdBefore`

**EvidenceOrderInput:**
- `field: EvidenceOrderField!` (CREATED_AT, NAME)
- `direction: SortOrderDirection` (ASC, DESC)

---

## Release Bundle Schema

### Query Entry Point

```
releaseBundleVersion: ReleaseBundleVersionQueries!
```

### Release Bundle Queries

| Query | Parameters | Returns |
|-------|------------|---------|
| `getVersion` | `name: String!`, `version: String!`, `repositoryKey?: String`, `projectKey?: String` | ReleaseBundleVersion or null |

Default `repositoryKey`: `release-bundles-v2`.

### ReleaseBundleVersion Output Type

| Field | Type |
|-------|------|
| createdBy | String |
| artifactsConnection | ReleaseBundleVersionArtifactConnection |
| evidenceConnection | EvidenceConnection |
| fromBuilds | ReleaseBundleVersionBuild |

### ReleaseBundleVersionArtifactConnection Arguments

| Argument | Type | Description |
|----------|------|-------------|
| first | Int | Items per page |
| after | Cursor | Pagination cursor |
| where | ReleaseBundleVersionArtifactWhenInput | e.g. `{ hasEvidence: true }` |

### ReleaseBundleVersionArtifact

| Field | Type |
|-------|------|
| path, name | String |
| sha256 | Sha256 |
| packageType, packageName | String |
| size | Int |
| properties | ReleaseBundleVersionArtifactProperty |
| evidenceConnection | EvidenceConnection |

### ReleaseBundleVersionBuild

| Field | Type |
|-------|------|
| name, number | String |
| startedAt | Date |
| repositoryKey | String |
| evidenceConnection | EvidenceConnection |

---

## AppTrust (Applications) — Federation

For customers with AppTrust, application versions can include federated evidence:

```
applications {
  getApplicationVersion(applicationKey: "my-app", version: "1.0.0") {
    application { key, displayName }
    version, tag, createdAt, createdBy
    status, releaseStatus
    evidence(first: 10, verified: true) { ... }
  }
}
```

---

## Common Types

### PageInfo

| Field | Type |
|-------|------|
| hasNextPage | Boolean |
| endCursor | Cursor |

### Scalar Types

| Type | Description |
|------|-------------|
| Date | ISO 8601 date-time (e.g. 2024-11-05T13:15:30.972Z) |
| Sha256 | 64 hex characters |
| JSON | Arbitrary JSON |
| SortOrderDirection | ASC, DESC |

---

## Best Practices

1. **Pagination:** Use `first` and `after` for large result sets.
2. **Field selection:** Request only the fields you need.
3. **Filtering:** Use `where` in the query instead of filtering client-side.
4. **Variables:** Use variables for dynamic values to keep queries reusable.

---

## Query Examples Summary

| Example | Description |
|---------|-------------|
| Search evidence by subject | `evidence.searchEvidence(where: { hasSubjectWith: {...} })` |
| Get release bundle with artifacts/evidence | `releaseBundleVersion.getVersion(...)` with `artifactsConnection`, `evidenceConnection` |
| Get application version with evidence | `applications.getApplicationVersion(...)` with `evidence` (AppTrust) |
