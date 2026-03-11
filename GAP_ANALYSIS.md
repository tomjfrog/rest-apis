# Gap Analysis: Endpoints Needing New OpenAPI Specs

Compares the endpoint inventory (from All Platform REST APIs.pdf) against existing specs:
- `builds-api.openapi.yaml`
- `artifacts-and-storage-api.openapi.yaml`
- `apptrust-api.openapi.yaml`

**Total gaps (endpoints not yet in specs):** 615

## Recommended New Specs (One per Category)

Build one OpenAPI spec per category to keep each file manageable. Ordered by endpoint count (largest first).

| Spec File | Category | Endpoints | Description |
|-----------|----------|-----------|-------------|
| `artifactory-repos-api.openapi.yaml` | artifactory-repos | 93 | Federation, reindex, package repos (alpine, maven, npm, etc.), GPG |
| `artifactory-security-api.openapi.yaml` | artifactory-security | 68 | Users, groups, security config (Artifactory legacy) |
| `artifactory-system-api.openapi.yaml` | artifactory-system | 59 | JMIS, support bundle, usage |
| `distribution-api.openapi.yaml` | distribution | 56 | Distribution, export, trackers, remote delete |
| `artifactory-archive-api.openapi.yaml` | artifactory-archive | 47 | Smart archiving, cold storage, retention policies |
| `access-identity-api.openapi.yaml` | access-identity | 35 | OIDC, SAML, LDAP, SCIM |
| `lifecycle-release-bundles-api.openapi.yaml` | lifecycle-release-bundles | 27 | Release Bundle v2 create, finalize, promote, rollback |
| `access-projects-api.openapi.yaml` | access-projects | 26 | Projects, roles, groups, users, environments |
| `artifactory-cleanup-api.openapi.yaml` | artifactory-cleanup | 26 | Package, release bundle, build cleanup policies |
| `mc-api.openapi.yaml` | mc | 25 | Mission Control buckets |
| `access-security-api.openapi.yaml` | access-security | 16 | Tokens, vault, password policy, config |
| `artifactory-search-api.openapi.yaml` | artifactory-search | 15 | AQL, search |
| `access-system-api.openapi.yaml` | access-system | 13 | Federation, backup, environments |
| `xray-api.openapi.yaml` | xray | 13 | Xray policies, indexes |
| `worker-api.openapi.yaml` | worker | 12 | Worker APIs |
| `artifactory-artifacts-api.openapi.yaml` | artifactory-artifacts | 11 | Additional artifact ops (docker catalog, etc.) |
| `access-integrations-api.openapi.yaml` | access-integrations | 9 | AWS IAM, certs, Crowd, HTTP SSO |
| `event-api.openapi.yaml` | event | 7 | Event subscriptions |
| `jfconnect-api.openapi.yaml` | jfconnect | 7 | JF Connect |
| `access-permissions-api.openapi.yaml` | access-permissions | 6 | Permissions management |
| `artifactory-storage-api.openapi.yaml` | artifactory-storage | 5 | Additional storage ops |
| `bridge-api.openapi.yaml` | bridge | 5 | Bridge |
| `evidence-api.openapi.yaml` | evidence | 2 | Evidence prepare, search |
| `onemodel-graphql-api.openapi.yaml` | onemodel-graphql | 1 | GraphQL API |

*Smaller categories (artifactory-other 27, access-lifecycle 2, apptrust 2, etc.) may be merged into related specs or deferred.*

## Full Gap List by Category

### artifactory-repos (93 endpoints)

| Method | Path | Page |
|--------|------|------|
| GET | `/api/puppet/puppet-local/v3/modules/` | 418 |
| POST | `/artifactory/api/alpine/{repoKey}/reindex` | 422 |
| POST | `/artifactory/api/bower/{repoKey}/reindex` | 428 |
| POST | `/artifactory/api/cargo/{repoKey}/reindex[` | 430 |
| POST | `/artifactory/api/cocoapods/{repoKey}/reindex` | 423 |
| POST | `/artifactory/api/conan/conan-local/reindex[` | 430 |
| POST | `/artifactory/api/conda/conda-local/reindex[` | 430 |
| POST | `/artifactory/api/cran/reindex/cran-local[` | 429 |
| POST | `/artifactory/api/deb/$repoKey/snapshot(` | 427 |
| POST | `/artifactory/api/deb/indexCached/{repoKey}` | 427 |
| POST | `/artifactory/api/deb/reindex/{repoKey}` | 427 |
| DELETE | `/artifactory/api/federation/binaries/failures/delete` | 463 |
| GET | `/artifactory/api/federation/binaries/failures/list` | 461 |
| PUT | `/artifactory/api/federation/binaries/failures/replay` | 462 |
| POST | `/artifactory/api/federation/configSync/<repositoryKey>` | 443 |
| POST | `/artifactory/api/federation/convertToLocal` | 437 |
| POST | `/artifactory/api/federation/forceFullSync/{RepoKey}` | 442 |
| POST | `/artifactory/api/federation/fullSync/{localRepoName}[` | 441 |
| GET | `/artifactory/api/federation/inconsistentRepos` | 439 |
| POST | `/artifactory/api/federation/migrate/{buildInfoRepoName}` | 439 |
| POST | `/artifactory/api/federation/migrate/{localRepoName}` | 437 |
| PUT | `/artifactory/api/federation/prioritization/{repo-key}` | 453 |
| PUT | `/artifactory/api/federation/propagateCreatedTime` | 442 |
| POST | `/artifactory/api/federation/reconnect` | 440 |
| POST | `/artifactory/api/federation/removeMember` | 446 |
| GET | `/artifactory/api/federation/state` | 458 |
| GET | `/artifactory/api/federation/status/connectionStates/<repo-name>` | 447 |
| GET | `/artifactory/api/federation/status/mirrorsLag` | 459 |
| GET | `/artifactory/api/federation/status/repo/<REPO_NAME` | 454 |
| GET | `/artifactory/api/federation/status/stateList` | 449 |
| GET | `/artifactory/api/federation/status/stateSummary` | 452 |
| GET | `/artifactory/api/federation/status/unavailableMirrors` | 460 |
| POST | `/artifactory/api/gems/{repoKey}/reindex` | 431 |
| GET | `/artifactory/api/gems/{repoName}/api/v1/versions/{gemName}.<json|yaml>` | 154 |
| PUT | `/artifactory/api/gpg/key/private` | 391 |
| GET | `/artifactory/api/gpg/key/public` | 390 |
| PUT | `/artifactory/api/gpg/key/public` | 389 |
| PUT | `/artifactory/api/gpg/passphrase` | 391 |
| POST | `/artifactory/api/helm/helm-local/org/project/reindex` | 429 |
| POST | `/artifactory/api/helm/helm-local/reindex` | 429 |
| POST | `/artifactory/api/helm/helm-local/{path-for-partial-reindex}/reindex` | 429 |
| POST | `/artifactory/api/helm/{repoKey}/reindex` | 429 |
| POST | `/artifactory/api/import/repositories` | 484 |
| POST | `/artifactory/api/maven/calculateMetadata/{repoKey}/{folder-path}` | 424 |
| POST | `/artifactory/api/maven/generatePom/{repoKey}/{jar-file-path}` | 425 |
| POST | `/artifactory/api/maven[` | 424 |
| POST | `/artifactory/api/npm/{repoKey}/reindex` | 424 |
| POST | `/artifactory/api/nuget/{repoKey}/reindex` | 423 |
| POST | `/artifactory/api/opkg/reindex/{repoKey}` | 428 |
| POST | `/artifactory/api/pub/{repoKey}/reindex[` | 431 |
| GET | `/artifactory/api/puppet/{repoKey}/v3/modules` | 417 |
| GET | `/artifactory/api/puppet/{repoKey}/v3/modules/{user}-{module}` | 418 |
| GET | `/artifactory/api/puppet/{repoKey}/v3/releases` | 419 |
| GET | `/artifactory/api/puppet/{repoKey}/v3/releases/{user}-{module}-{version}` | 420 |
| GET | `/artifactory/api/pypi/<REPOSITORY>/pypi/<PACKAGE>/<VERSION>/json` | 426 |
| GET | `/artifactory/api/pypi/<REPOSITORY>/pypi/<PACKAGE>/json` | 425 |
| POST | `/artifactory/api/pypi/{repoKey}/reindex[` | 425 |
| GET | `/artifactory/api/release/bundles` | 477 |
| DELETE | `/artifactory/api/release/bundles/source/{bundle-name}/{bundle-version}` | 478 |
| GET | `/artifactory/api/release/bundles/{bundle-name}` | 478 |
| GET | `/artifactory/api/release/bundles/{bundle-name}/{bundle-version}` | 478 |
| GET | `/artifactory/api/release/bundles/{bundle-name}/{bundle-version}[` | 478 |
| POST | `/artifactory/api/release/import` | 479 |
| GET | `/artifactory/api/release/import/{name}/{version}/status` | 479 |
| GET | `/artifactory/api/repositories/configurations` | 416 |
| GET | `/artifactory/api/repositories/existence` | 411 |
| DELETE | `/artifactory/api/repositories/libs-release-local` | 422 |
| POST | `/artifactory/api/repositories/libs-release-local` | 420 |
| PUT | `/artifactory/api/repositories/libs-release-local` | 410 |
| GET | `/artifactory/api/repositories/{remoteRepoName}/configuration` | 422 |
| DELETE | `/artifactory/api/repositories/{repoKey}` | 422 |
| GET | `/artifactory/api/repositories/{repoKey}` | 415 |
| POST | `/artifactory/api/repositories/{repoKey}` | 420 |
| PUT | `/artifactory/api/repositories/{repoKey}` | 410 |
| POST | `/artifactory/api/swift/{repoKey}/reindex` | 431 |
| POST | `/artifactory/api/terraform/{repoKey}/reindex` | 432 |
| GET | `/artifactory/api/v2/federation/status/repo/<REPO_NAME>` | 456 |
| DELETE | `/artifactory/api/v2/repositories/<repo-name>/keyPairs` | 393 |
| POST | `/artifactory/api/v2/repositories/<repo-name>/keyPairs` | 393 |
| DELETE | `/artifactory/api/v2/repositories/<repo-name>/keyPairs/primary` | 395 |
| POST | `/artifactory/api/v2/repositories/<repo-name>/keyPairs/primary` | 394 |
| GET | `/artifactory/api/v2/repositories/<repo-name>/keyPairs/primary/public` | 393 |
| POST | `/artifactory/api/v2/repositories/<repo-name>/keyPairs/promote` | 395 |
| DELETE | `/artifactory/api/v2/repositories/<repo-name>/keyPairs/secondary` | 395 |
| POST | `/artifactory/api/v2/repositories/<repo-name>/keyPairs/secondary` | 395 |
| GET | `/artifactory/api/v2/repositories/<repo-name>/keyPairs/secondary/public` | 394 |
| GET | `/artifactory/api/v2/repositories/batch` | 413 |
| POST | `/artifactory/api/v2/repositories/batch` | 421 |
| PUT | `/artifactory/api/v2/repositories/batch` | 410 |
| GET | `/artifactory/api/v2/repositories/{repoKey}` | 415 |

### artifactory-security (68 endpoints)

| Method | Path | Page |
|--------|------|------|
| DELETE | `/artifactory/api/security/apiKey` | 386 |
| GET | `/artifactory/api/security/apiKey` | 385 |
| POST | `/artifactory/api/security/apiKey` | 385 |
| PUT | `/artifactory/api/security/apiKey` | 385 |
| DELETE | `/artifactory/api/security/apiKey/{username}` | 386 |
| DELETE | `/artifactory/api/security/certificates/cert1` | 398 |
| GET | `/artifactory/api/security/configuration/passwordExpirationPolicy` | 383 |
| PUT | `/artifactory/api/security/configuration/passwordExpirationPolicy` | 383 |
| GET | `/artifactory/api/security/encryptedPassword` | 382 |
| GET | `/artifactory/api/security/groups` | 401 |
| PUT | `/artifactory/api/security/groups` | 402 |
| DELETE | `/artifactory/api/security/groups/dev-leads` | 403 |
| POST | `/artifactory/api/security/groups/dev-leads` | 403 |
| DELETE | `/artifactory/api/security/groups/{groupName}` | 403 |
| GET | `/artifactory/api/security/groups/{groupName}` | 402 |
| POST | `/artifactory/api/security/groups/{groupName}` | 403 |
| PUT | `/artifactory/api/security/groups/{groupName}` | 402 |
| GET | `/artifactory/api/security/keypair` | 397 |
| POST | `/artifactory/api/security/keypair` | 391 |
| PUT | `/artifactory/api/security/keypair` | 396 |
| GET | `/artifactory/api/security/keypair/public/repositories/{repoKey}` | 392 |
| POST | `/artifactory/api/security/keypair/verify` | 396 |
| DELETE | `/artifactory/api/security/keypair/{keyPairName}` | 392 |
| GET | `/artifactory/api/security/keypair/{keyPairName}` | 392 |
| POST | `/artifactory/api/security/keys/trusted` | 390 |
| GET | `/artifactory/api/security/lockedUsers` | 384 |
| GET | `/artifactory/api/security/permissions` | 386 |
| PUT | `/artifactory/api/security/permissions/populateCaches` | 387 |
| DELETE | `/artifactory/api/security/permissions/{permissionTargetName}` | 388 |
| GET | `/artifactory/api/security/permissions/{permissionTargetName}` | 387 |
| PUT | `/artifactory/api/security/permissions/{permissionTargetName}` | 387 |
| GET | `/artifactory/api/security/token` | 406 |
| POST | `/artifactory/api/security/token` | 403 |
| POST | `/artifactory/api/security/token/revoke` | 407 |
| POST | `/artifactory/api/security/unlockAllUsers` | 385 |
| POST | `/artifactory/api/security/unlockUsers` | 384 |
| POST | `/artifactory/api/security/unlockUsers/{userName}` | 401 |
| GET | `/artifactory/api/security/userLockPolicy` | 384 |
| PUT | `/artifactory/api/security/userLockPolicy` | 384 |
| GET | `/artifactory/api/security/users` | 399 |
| POST | `/artifactory/api/security/users/authorization/changePassword` | 401 |
| POST | `/artifactory/api/security/users/authorization/expirePassword` | 382 |
| POST | `/artifactory/api/security/users/authorization/expirePassword/davids` | 400 |
| POST | `/artifactory/api/security/users/authorization/expirePassword/{userName}` | 400 |
| POST | `/artifactory/api/security/users/authorization/expirePasswordForAllUsers` | 408 |
| POST | `/artifactory/api/security/users/authorization/unexpirePassword/davids` | 383 |
| POST | `/artifactory/api/security/users/authorization/unexpirePassword/{userName}` | 383 |
| DELETE | `/artifactory/api/security/users/davids` | 400 |
| POST | `/artifactory/api/security/users/davids` | 400 |
| PUT | `/artifactory/api/security/users/davids` | 399 |
| DELETE | `/artifactory/api/security/users/{userName}` | 400 |
| GET | `/artifactory/api/security/users/{userName}` | 382 |
| POST | `/artifactory/api/security/users/{userName}` | 400 |
| PUT | `/artifactory/api/security/users/{userName}` | 399 |
| GET | `/artifactory/api/system/security` | 388 |
| POST | `/artifactory/api/system/security` | 408 |
| GET | `/artifactory/api/system/security/certificates` | 397 |
| DELETE | `/artifactory/api/system/security/certificates/{Certificate_alias}` | 398 |
| POST | `/artifactory/api/system/security/certificates/{Certificate_alias}` | 398 |
| GET | `/artifactory/api/v2/security/permissions` | 506 |
| GET | `/artifactory/api/v2/security/permissions/groups/<group_name>` | 509 |
| DELETE | `/artifactory/api/v2/security/permissions/populateCaches` | 510 |
| POST | `/artifactory/api/v2/security/permissions/populateCaches` | 508 |
| PUT | `/artifactory/api/v2/security/permissions/populateCaches` | 507 |
| GET | `/artifactory/api/v2/security/permissions/users/<user_name>` | 508 |
| DELETE | `/artifactory/api/v2/security/permissions/{permissionTargetName}` | 510 |
| POST | `/artifactory/api/v2/security/permissions/{permissionTargetName}` | 508 |
| PUT | `/artifactory/api/v2/security/permissions/{permissionTargetName}` | 507 |

### artifactory-system (59 endpoints)

| Method | Path | Page |
|--------|------|------|
| DELETE | `/api/jmis/v1/allowlist/{serverName}` | 696 |
| GET | `/api/jmis/v1/allowlist/{serverName}` | 695 |
| POST | `/api/jmis/v1/allowlist/{serverName}` | 695 |
| GET | `/api/jmis/v1/ip` | 690 |
| DELETE | `/api/jmis/v1/private` | 706 |
| GET | `/api/jmis/v1/private` | 704 |
| POST | `/api/jmis/v1/private` | 705 |
| GET | `/api/jmis/v1/regions` | 690 |
| GET | `/api/jmis/v1/servers` | 691 |
| GET | `/api/jmis/v1/ssl` | 700 |
| POST | `/api/jmis/v1/ssl/manage_domains` | 703 |
| POST | `/api/jmis/v1/ssl/renew` | 701 |
| POST | `/api/jmis/v1/ssl/submit` | 698 |
| POST | `/api/jmis/v1/ssl/validate` | 702 |
| GET | `/api/usage/v1/export/<scenario>` | 692 |
| GET | `/api/v1/system/configStatus` | 856 |
| GET | `/api/v1/system/health` | 857 |
| GET | `/api/v1/system/info` | 856 |
| GET | `/api/v1/systemCodes` | 853 |
| DELETE | `/api/v1/systemConfigs/loggers` | 859 |
| GET | `/api/v1/systemConfigs/loggers` | 859 |
| PUT | `/api/v1/systemConfigs/loggers` | 858 |
| GET | `/artifactory/api/export/system` | 485 |
| POST | `/artifactory/api/export/system` | 485 |
| GET | `/artifactory/api/import/system` | 484 |
| POST | `/artifactory/api/import/system` | 485 |
| GET | `/artifactory/api/system/configuration` | 672 |
| PATCH | `/artifactory/api/system/configuration` | 673 |
| POST | `/artifactory/api/system/configuration` | 673 |
| PUT | `/artifactory/api/system/configuration/baseUrl` | 667 |
| GET | `/artifactory/api/system/configuration/reverseProxy/nginx` | 671 |
| GET | `/artifactory/api/system/configuration/webServer` | 669 |
| POST | `/artifactory/api/system/configuration/webServer` | 670 |
| DELETE | `/artifactory/api/system/debug/loggers` | 476 |
| POST | `/artifactory/api/system/debug/loggers` | 474 |
| GET | `/artifactory/api/system/debug/loggers/{className}` | 475 |
| POST | `/artifactory/api/system/decrypt` | 389 |
| POST | `/artifactory/api/system/encrypt` | 389 |
| GET | `/artifactory/api/system/license` | 667 |
| DELETE | `/artifactory/api/system/licenses` | 669 |
| GET | `/artifactory/api/system/licenses` | 668 |
| POST | `/artifactory/api/system/licenses` | 667 |
| GET | `/artifactory/api/system/logs/config` | 483 |
| GET | `/artifactory/api/system/logs/data` | 483 |
| POST | `/artifactory/api/system/migration/sha2/start` | 671 |
| POST | `/artifactory/api/system/migration/sha2/stop` | 672 |
| GET | `/artifactory/api/system/ping` | 665 |
| GET | `/artifactory/api/system/service_id` | 397 |
| POST | `/artifactory/api/system/support/bundle/` | 687 |
| DELETE | `/artifactory/api/system/support/bundle/B1-1551008826805` | 689 |
| GET | `/artifactory/api/system/support/bundle/B1-1551008826805` | 689 |
| DELETE | `/artifactory/api/system/support/bundle/{bundle-id}` | 689 |
| GET | `/artifactory/api/system/support/bundle/{bundle-id}` | 689 |
| GET | `/artifactory/api/system/support/bundles` | 688 |
| GET | `/artifactory/api/system/support/bundles/` | 688 |
| POST | `/artifactory/api/system/verifyconnection` | 666 |
| GET | `/artifactory/api/system/version` | 666 |
| GET | `/artifactory/api/v1/system/liveness` | 665 |
| GET | `/artifactory/api/v1/system/readiness` | 665 |

### distribution (56 endpoints)

| Method | Path | Page |
|--------|------|------|
| POST | `/distribution/api/v1/distribution/:name/:version/delete` | 738 |
| POST | `/distribution/api/v1/distribution/{name}/{version}` | 736 |
| PUT | `/distribution/api/v1/distribution/{name}/{version}/abort` | 737 |
| POST | `/distribution/api/v1/dynamic/distribute` | 719 |
| DELETE | `/distribution/api/v1/export/release_bundle/{name}/{version}` | 756 |
| POST | `/distribution/api/v1/export/release_bundle/{name}/{version}` | 755 |
| GET | `/distribution/api/v1/export/release_bundle/{name}/{version}/status` | 755 |
| GET | `/distribution/api/v1/keys/gpg` | 715 |
| PUT | `/distribution/api/v1/keys/gpg` | 710 |
| GET | `/distribution/api/v1/keys/gpg/aliases` | 714 |
| GET | `/distribution/api/v1/keys/gpg/{alias-name}` | 714 |
| DELETE | `/distribution/api/v1/keys/gpg/{alias_name}` | 714 |
| PUT | `/distribution/api/v1/keys/gpg/{alias_name}` | 714 |
| POST | `/distribution/api/v1/keys/{protocol:` | 711 |
| POST | `/distribution/api/v1/maintenance/distributeByLastDays` | 771 |
| POST | `/distribution/api/v1/maintenance/execute/stop_all` | 769 |
| POST | `/distribution/api/v1/maintenance/execute/unlock_stuck` | 770 |
| GET | `/distribution/api/v1/maintenance/generate_token/stop_all` | 769 |
| GET | `/distribution/api/v1/maintenance/generate_token/unlock_stuck` | 770 |
| GET | `/distribution/api/v1/metrics` | 743 |
| POST | `/distribution/api/v1/release_bundle` | 715 |
| DELETE | `/distribution/api/v1/release_bundle/:name` | 728 |
| GET | `/distribution/api/v1/release_bundle/:name/:LATEST` | 727 |
| DELETE | `/distribution/api/v1/release_bundle/:name/:version` | 728 |
| PUT | `/distribution/api/v1/release_bundle/:name/:version` | 720 |
| GET | `/distribution/api/v1/release_bundle/:name/:version/distribution` | 741 |
| GET | `/distribution/api/v1/release_bundle/:name/:version/distribution/:tracker_id` | 742 |
| POST | `/distribution/api/v1/release_bundle/:name/:version/sign` | 723 |
| POST | `/distribution/api/v1/release_bundle/:name/:version/trigger_xray_scan` | 773 |
| GET | `/distribution/api/v1/release_bundle/:name/:version[` | 725 |
| GET | `/distribution/api/v1/release_bundle/:name/distribution` | 740 |
| GET | `/distribution/api/v1/release_bundle/:name[` | 724 |
| GET | `/distribution/api/v1/release_bundle/distribution` | 739 |
| GET | `/distribution/api/v1/release_bundle[` | 724 |
| GET | `/distribution/api/v1/security/permissions` | 761 |
| DELETE | `/distribution/api/v1/security/permissions/:name` | 763 |
| GET | `/distribution/api/v1/security/permissions/:name` | 762 |
| PUT | `/distribution/api/v1/security/permissions/:name` | 760 |
| GET | `/distribution/api/v1/security/token` | 759 |
| POST | `/distribution/api/v1/security/token` | 757 |
| POST | `/distribution/api/v1/security/token/revoke` | 759 |
| GET | `/distribution/api/v1/system/info` | 709 |
| GET | `/distribution/api/v1/system/ping` | 708 |
| GET | `/distribution/api/v1/system/settings` | 709 |
| POST | `/distribution/api/v1/system/settings` | 710 |
| POST | `/distribution/api/v1/system/support/bundle` | 764 |
| DELETE | `/distribution/api/v1/system/support/bundle/bundle_id` | 768 |
| GET | `/distribution/api/v1/system/support/bundle/bundle_id` | 767 |
| PUT | `/distribution/api/v1/system/support/bundle/bundle_id` | 765 |
| GET | `/distribution/api/v1/system/support/bundle/bundle_id/archive` | 767 |
| GET | `/distribution/api/v1/system/support/bundles` | 768 |
| GET | `/distribution/api/v2/release_bundle/received` | 728 |
| GET | `/distribution/api/v2/release_bundle/received/{release_bundle_name}` | 730 |
| DELETE | `/distribution/api/v2/release_bundle/received/{release_bundle_name}/{release_bundle_version}` | 734 |
| GET | `/distribution/api/v2/release_bundle/received/{release_bundle_name}/{release_bundle_version}/artifacts` | 733 |
| GET | `/distribution/api/v2/release_bundle/received/{release_bundle_name}/{release_bundle_version}/status` | 732 |

### artifactory-archive (47 endpoints)

| Method | Path | Page |
|--------|------|------|
| POST | `/api/retention/archive/policies/convertToAql` | 289 |
| POST | `/api/retention/searchPackages` | 281 |
| GET | `/api/system/support/bundle/B1-1551008826805/archive` | 690 |
| GET | `/api/system/support/bundle/{bundle-id}/archive` | 690 |
| GET | `/artifactory/api/archive/download/my-local-repo/path/to/folder` | 146 |
| GET | `/artifactory/api/archive/v2/packages/policies` | 267 |
| PUT | `/artifactory/api/archive/v2/packages/policies/forceDisableAll` | 279 |
| GET | `/artifactory/api/archive/v2/packages/policies/runs/downloadReport` | 263 |
| GET | `/artifactory/api/archive/v2/packages/policies/runs/summaryReports` | 264 |
| DELETE | `/artifactory/api/archive/v2/packages/policies/{policyKey}` | 279 |
| GET | `/artifactory/api/archive/v2/packages/policies/{policyKey}` | 272 |
| POST | `/artifactory/api/archive/v2/packages/policies/{policyKey}` | 257 |
| PUT | `/artifactory/api/archive/v2/packages/policies/{policyKey}` | 275 |
| POST | `/artifactory/api/archive/v2/packages/policies/{policyKey}/enablement` | 261 |
| PUT | `/artifactory/api/archive/v2/packages/policies/{policyKey}/run` | 262 |
| PUT | `/artifactory/api/archive/v2/policies/runs/forceStopAll` | 280 |
| PUT | `/artifactory/api/archive/v2/policies/runs/{runId}` | 280 |
| POST | `/artifactory/api/archive/v2/restore/packages` | 282 |
| GET | `/artifactory/api/retention/archive/executions` | 314 |
| GET | `/artifactory/api/retention/archive/policies` | 300 |
| POST | `/artifactory/api/retention/archive/policies/preview` | 307 |
| DELETE | `/artifactory/api/retention/archive/policies/{key}` | 299 |
| POST | `/artifactory/api/retention/archive/policies/{key}` | 284 |
| PUT | `/artifactory/api/retention/archive/policies/{key}` | 294 |
| POST | `/artifactory/api/retention/archive/policies/{key}/preview` | 306 |
| POST | `/artifactory/api/retention/archive/policies/{key}/stop` | 299 |
| POST | `/artifactory/api/retention/archive/policies/{key}/trigger` | 294 |
| GET | `/artifactory/api/retention/archive/policies/{policyKey}` | 303 |
| GET | `/artifactory/api/retention/namespace` | 311 |
| POST | `/artifactory/api/retention/restore` | 311 |
| GET | `/artifactory/api/retention/restore/executions` | 316 |
| POST | `/artifactory/api/retention/search` | 309 |
| POST | `/artifactory/api/retention/searchPackages` | 310 |
| GET | `/artifactory/api/search/archive` | 371 |
| GET | `/artifactory/api/v1/bundle/retention/audit` | 489 |
| GET | `/artifactory/api/v1/bundle/retention/config` | 487 |
| POST | `/artifactory/api/v1/bundle/retention/config` | 487 |
| GET | `/artifactory/api/v1/bundle/retention/config/enable` | 486 |
| POST | `/artifactory/api/v1/bundle/retention/config/enable` | 487 |
| POST | `/artifactory/api/v1/bundle/retention/delete` | 489 |
| POST | `/artifactory/api/v1/bundle/retention/keep` | 490 |
| POST | `/artifactory/api/v1/bundle/retention/report` | 488 |
| GET | `/artifactory/api/vcs/downloadBranch/{repoKey}/{userOrg}/{repo}/archive/refs/{branch-name}` | 436 |
| GET | `/artifactory/api/vcs/downloadBranchFile/{repoKey}/{userOrg}/{repo}/archive/refs/{branch-name}!{file-` | 436 |
| GET | `/artifactory/api/vcs/downloadTag/{repoKey}/{userOrg}/{repo}/archive/refs/{tag-name}` | 436 |
| GET | `/artifactory/api/vcs/downloadTagFile/{repoKey}/{userOrg}/{repo}/archive/refs/{tag-name}!{file-path}` | 436 |
| GET | `/artifactory/repo-key/path/to/artifact.jar!/path/to/archived/resource` | 146 |

### access-identity (35 endpoints)

| Method | Path | Page |
|--------|------|------|
| GET | `/access/api/v1/ldap/settings` | 676 |
| POST | `/access/api/v1/ldap/settings` | 675 |
| PUT | `/access/api/v1/ldap/settings` | 677 |
| DELETE | `/access/api/v1/ldap/settings/{ldap_setting_key}` | 677 |
| GET | `/access/api/v1/ldap/settings/{ldap_setting_key}` | 677 |
| GET | `/access/api/v1/oidc` | 568 |
| POST | `/access/api/v1/oidc` | 566 |
| PUT | `/access/api/v1/oidc` | 570 |
| POST | `/access/api/v1/oidc/token` | 579 |
| DELETE | `/access/api/v1/oidc/{provider` | 571 |
| GET | `/access/api/v1/oidc/{provider` | 569 |
| POST | `/access/api/v1/oidc/{provider_name}/identity_mappings` | 571 |
| GET | `/access/api/v1/oidc/{provider_name}/identity_mappings/` | 574 |
| GET | `/access/api/v1/oidc/{provider_name}/identity_mappings/{identity_mapping_name}` | 576 |
| DELETE | `/access/api/v1/oidc/{provider_name}/identity_mappings/{mapping_name}` | 579 |
| PUT | `/access/api/v1/oidc/{provider_name}/identity_mappings/{mapping_name}` | 578 |
| GET | `/access/api/v1/saml` | 680 |
| POST | `/access/api/v1/saml` | 681 |
| GET | `/access/api/v1/saml/{saml_setting_name}` | 681 |
| DELETE | `/access/api/v1/saml/{setting_name}` | 682 |
| PUT | `/access/api/v1/saml/{setting_name}` | 682 |
| GET | `/access/api/v1/scim/v2/Groups` | 562 |
| POST | `/access/api/v1/scim/v2/Groups` | 564 |
| DELETE | `/access/api/v1/scim/v2/Groups/<groupName>` | 566 |
| PATCH | `/access/api/v1/scim/v2/Groups/<groupName>` | 565 |
| GET | `/access/api/v1/scim/v2/ResourceTypes` | 547 |
| GET | `/access/api/v1/scim/v2/Schemas` | 548 |
| GET | `/access/api/v1/scim/v2/Schemas/<schemaID>` | 552 |
| GET | `/access/api/v1/scim/v2/ServiceProviderConfigs` | 556 |
| GET | `/access/api/v1/scim/v2/Users` | 557 |
| POST | `/access/api/v1/scim/v2/Users` | 559 |
| DELETE | `/access/api/v1/scim/v2/Users/<id>` | 562 |
| GET | `/access/api/v1/scim/v2/Users/<id>` | 558 |
| PATCH | `/access/api/v1/scim/v2/Users/<id>` | 561 |
| PUT | `/access/api/v1/scim/v2/Users/<id>` | 560 |

### lifecycle-release-bundles (27 endpoints)

| Method | Path | Page |
|--------|------|------|
| PUT | `/lifecycle/api/v2/distribution/abort/{release_bundle_name}/{release_bundle_version}` | 220 |
| POST | `/lifecycle/api/v2/distribution/distribute/{release_bundle_name}/{release_bundle_version}` | 218 |
| DELETE | `/lifecycle/api/v2/distribution/export/delete/{release_bundle_name}/{release_bundle_version}` | 228 |
| GET | `/lifecycle/api/v2/distribution/export/status/{release_bundle_name}/{release_bundle_version}` | 227 |
| POST | `/lifecycle/api/v2/distribution/export/{release_bundle_name}/{release_bundle_version}` | 227 |
| POST | `/lifecycle/api/v2/distribution/key/propagate/{key_name}` | 225 |
| POST | `/lifecycle/api/v2/distribution/remote_delete/{release_bundle_name}/{release_bundle_version}` | 224 |
| GET | `/lifecycle/api/v2/distribution/trackers/{release_bundle_name}/{release_bundle_version}/{distribution_id}` | 223 |
| GET | `/lifecycle/api/v2/promotion/records/{name}` | 206 |
| GET | `/lifecycle/api/v2/promotion/records/{name}/{version}` | 209 |
| POST | `/lifecycle/api/v2/promotion/records/{name}/{version}` | 202 |
| DELETE | `/lifecycle/api/v2/promotion/records/{name}/{version}/{created_mills}` | 216 |
| GET | `/lifecycle/api/v2/promotion/records/{name}/{version}/{created_mills}` | 212 |
| GET | `/lifecycle/api/v2/promotion/statuses/{name}/{version}/{created_millis}` | 213 |
| PATCH | `/lifecycle/api/v2/release_bundle` | 169 |
| POST | `/lifecycle/api/v2/release_bundle` | 157 |
| GET | `/lifecycle/api/v2/release_bundle/groups` | 176 |
| GET | `/lifecycle/api/v2/release_bundle/names` | 175 |
| GET | `/lifecycle/api/v2/release_bundle/records/{name}` | 177 |
| GET | `/lifecycle/api/v2/release_bundle/records/{name}/{version}` | 188 |
| PUT | `/lifecycle/api/v2/release_bundle/records/{name}/{version}/tag` | 173 |
| DELETE | `/lifecycle/api/v2/release_bundle/records/{rb-name}/{rb-version}` | 200 |
| DELETE | `/lifecycle/api/v2/release_bundle/records/{rb-name}/{rb-version}/tag` | 174 |
| GET | `/lifecycle/api/v2/release_bundle/search-by-artifact` | 192 |
| GET | `/lifecycle/api/v2/release_bundle/signatures/{name}/{version}` | 198 |
| GET | `/lifecycle/api/v2/release_bundle/statuses/{name}/{version}` | 199 |
| POST | `/lifecycle/api/v2/release_bundle/{name}/{version}/finalize` | 172 |

### access-projects (26 endpoints)

| Method | Path | Page |
|--------|------|------|
| GET | `/access/api/v1/ldap/groups` | 678 |
| POST | `/access/api/v1/ldap/groups` | 678 |
| PUT | `/access/api/v1/ldap/groups` | 679 |
| DELETE | `/access/api/v1/ldap/groups/{ldap_group_setting_name}` | 680 |
| GET | `/access/api/v1/ldap/groups/{ldap_group_setting_name}` | 679 |
| POST | `/access/api/v1/ldap/groups/{name}/refresh` | 679 |
| GET | `/access/api/v1/projects/{project_key}/environments` | 608 |
| POST | `/access/api/v1/projects/{project_key}/environments` | 606 |
| DELETE | `/access/api/v1/projects/{project_key}/environments/{environment_name}` | 608 |
| GET | `/access/api/v2/groups` | 518 |
| POST | `/access/api/v2/groups` | 519 |
| DELETE | `/access/api/v2/groups/{name}` | 521 |
| GET | `/access/api/v2/groups/{name}` | 518 |
| PATCH | `/access/api/v2/groups/{name}` | 520 |
| PATCH | `/access/api/v2/groups/{name}/members` | 521 |
| GET | `/access/api/v2/users` | 512 |
| POST | `/access/api/v2/users` | 514 |
| POST | `/access/api/v2/users/expire_password_for_all_users` | 517 |
| POST | `/access/api/v2/users/unexpire_password_for_all_users` | 517 |
| DELETE | `/access/api/v2/users/{username}` | 515 |
| GET | `/access/api/v2/users/{username}` | 511 |
| PATCH | `/access/api/v2/users/{username}` | 515 |
| PATCH | `/access/api/v2/users/{username}/groups` | 516 |
| PUT | `/access/api/v2/users/{username}/password` | 516 |
| POST | `/access/api/v2/users/{username}/password/expire` | 517 |
| POST | `/access/api/v2/users/{username}/unlock` | 517 |

### artifactory-cleanup (26 endpoints)

| Method | Path | Page |
|--------|------|------|
| GET | `/artifactory/api/cleanup/builds/policies/` | 360 |
| DELETE | `/artifactory/api/cleanup/builds/policies/{policyKey}` | 366 |
| GET | `/artifactory/api/cleanup/builds/policies/{policyKey}` | 362 |
| POST | `/artifactory/api/cleanup/builds/policies/{policyKey}` | 356 |
| PUT | `/artifactory/api/cleanup/builds/policies/{policyKey}` | 364 |
| POST | `/artifactory/api/cleanup/builds/policies/{policyKey}/enablement` | 358 |
| PUT | `/artifactory/api/cleanup/builds/policies/{policyKey}/run` | 359 |
| GET | `/artifactory/api/cleanup/bundles/policies/` | 348 |
| PUT | `/artifactory/api/cleanup/bundles/policies/{key}` | 351 |
| DELETE | `/artifactory/api/cleanup/bundles/policies/{policyKey}` | 354 |
| GET | `/artifactory/api/cleanup/bundles/policies/{policyKey}` | 346 |
| POST | `/artifactory/api/cleanup/bundles/policies/{policyKey}` | 341 |
| POST | `/artifactory/api/cleanup/bundles/policies/{policyKey}/enablement` | 344 |
| PUT | `/artifactory/api/cleanup/bundles/policies/{policyKey}/run` | 345 |
| GET | `/artifactory/api/cleanup/packages/policies` | 325 |
| DELETE | `/artifactory/api/cleanup/packages/policies/{policyKey}` | 336 |
| GET | `/artifactory/api/cleanup/packages/policies/{policyKey}` | 328 |
| POST | `/artifactory/api/cleanup/packages/policies/{policyKey}` | 318 |
| PUT | `/artifactory/api/cleanup/packages/policies/{policyKey}` | 332 |
| POST | `/artifactory/api/cleanup/packages/policies/{policyKey}/enablement` | 323 |
| PUT | `/artifactory/api/cleanup/packages/policies/{policyKey}/run` | 324 |
| PUT | `/artifactory/api/cleanup/policies/forceDisableAll` | 369 |
| GET | `/artifactory/api/cleanup/policies/runs/downloadReport` | 337 |
| PUT | `/artifactory/api/cleanup/policies/runs/forceStopAll` | 369 |
| GET | `/artifactory/api/cleanup/policies/runs/summaryReports` | 337 |
| PUT | `/artifactory/api/cleanup/policies/runs/{runId}` | 368 |

### mc (25 endpoints)

| Method | Path | Page |
|--------|------|------|
| GET | `/mc/api/v1/buckets` | 657 |
| POST | `/mc/api/v1/buckets` | 657 |
| DELETE | `/mc/api/v1/buckets/main-bucket` | 658 |
| GET | `/mc/api/v1/buckets/{identifier}/report` | 659 |
| DELETE | `/mc/api/v1/buckets/{name}` | 658 |
| POST | `/mc/api/v1/buckets/{name}/acquire` | 660 |
| POST | `/mc/api/v1/buckets/{name}/deploy` | 660 |
| POST | `/mc/api/v1/buckets/{name}/release` | 661 |
| GET | `/mc/api/v1/federation` | 662 |
| PUT | `/mc/api/v1/federation/` | 663 |
| GET | `/mc/api/v1/federation/JPD-1` | 662 |
| GET | `/mc/api/v1/federation/candidates` | 663 |
| GET | `/mc/api/v1/federation/{JPD` | 661 |
| PUT | `/mc/api/v1/federation/{JPD` | 662 |
| GET | `/mc/api/v1/jpds` | 655 |
| POST | `/mc/api/v1/jpds` | 653 |
| GET | `/mc/api/v1/jpds/JPD-1` | 655 |
| PUT | `/mc/api/v1/jpds/JPD-3` | 654 |
| DELETE | `/mc/api/v1/jpds/JPD-321` | 656 |
| DELETE | `/mc/api/v1/jpds/{id}` | 656 |
| GET | `/mc/api/v1/jpds/{id}` | 655 |
| PUT | `/mc/api/v1/jpds/{id}` | 654 |
| PUT | `/mc/api/v1/system/backup/export` | 664 |
| PUT | `/mc/api/v1/system/backup/import` | 664 |
| GET | `/mc/api/v1/system/ping` | 664 |

### access-security (16 endpoints)

| Method | Path | Page |
|--------|------|------|
| GET | `/access/api/v1/config/security/authentication/basic_authentication_enabled` | 683 |
| PUT | `/access/api/v1/config/security/authentication/basic_authentication_enabled` | 683 |
| PATCH | `/access/api/v1/config/security/password_policy` | 582 |
| PUT | `/access/api/v1/config/security/password_policy` | 581 |
| GET | `/access/api/v1/config/token/default_expiry` | 540 |
| PUT | `/access/api/v1/config/token/default_expiry` | 540 |
| POST | `/access/api/v1/logshipping/config` | 583 |
| GET | `/access/api/v1/tokens` | 535 |
| POST | `/access/api/v1/tokens` | 528 |
| DELETE | `/access/api/v1/tokens/my-id-is-here` | 538 |
| GET | `/access/api/v1/tokens/my-id-is-here` | 537 |
| DELETE | `/access/api/v1/tokens/revoke` | 538 |
| GET | `/access/api/v1/vault/configs` | 585 |
| DELETE | `/access/api/v1/vault/configs/hashicorp` | 585 |
| PUT | `/access/api/v1/vault/configs/hashicorp` | 584 |
| POST | `/access/api/v1/vault/configs/test` | 586 |

### artifactory-other (16 endpoints)

| Method | Path | Page |
|--------|------|------|
| GET | `/api/v1/projects` | 861 |
| GET | `/api/v1/scim/v2/Groups` | 563 |
| GET | `/api/v1/scim/v2/Groups/<groupName>` | 563 |
| GET | `/api/versions/{repo}/{path}` | 379 |
| PUT | `/artifactory/api/v1/service_trust/pairing/{federated-repo/repokey}` | 542 |
| GET | `/artifactory/api/vcs/branches/{repoKey}/{userOrg}/{repo}` | 433 |
| GET | `/artifactory/api/vcs/refs/{repoKey}/{userOrg}/{repo}` | 433 |
| GET | `/artifactory/api/vcs/tags/{repoKey}/{userOrg}/{repo}` | 432 |
| POST | `/artifactory/api/yum/{repoKey}[` | 423 |
| DELETE | `/artifactory/libs` | 126 |
| GET | `/artifactory/libs` | 144 |
| PUT | `/artifactory/path1/to/repo-key/` | 141 |
| GET | `/artifactory/repo-key/path/to/artifact.ext` | 144 |
| PUT | `/artifactory/repo-key/path/to/artifact.ext` | 139 |
| PUT | `/artifactory/repo-key/path/to/directory/` | 147 |
| DELETE | `/artifactory/repo-key/path/to/file-or-folder` | 150 |

### artifactory-search (15 endpoints)

| Method | Path | Page |
|--------|------|------|
| POST | `/api/search/buildArtifacts` | 379 |
| GET | `/api/search/latestVersion` | 378 |
| POST | `/artifactory/api/search/aql` | 370 |
| GET | `/artifactory/api/search/artifact` | 370 |
| GET | `/artifactory/api/search/badChecksum` | 374 |
| GET | `/artifactory/api/search/checksum` | 373 |
| GET | `/artifactory/api/search/creation` | 375 |
| GET | `/artifactory/api/search/dates` | 374 |
| GET | `/artifactory/api/search/dependency` | 376 |
| GET | `/artifactory/api/search/gavc` | 371 |
| GET | `/artifactory/api/search/license[` | 377 |
| GET | `/artifactory/api/search/pattern` | 376 |
| GET | `/artifactory/api/search/prop` | 373 |
| GET | `/artifactory/api/search/usage` | 374 |
| GET | `/artifactory/api/search/versions` | 377 |

### access-system (13 endpoints)

| Method | Path | Page |
|--------|------|------|
| GET | `/access/api/v1/environments` | 605 |
| POST | `/access/api/v1/environments` | 603 |
| DELETE | `/access/api/v1/environments/{environment_name}` | 605 |
| POST | `/access/api/v1/environments/{environment_name}/rename` | 604 |
| POST | `/access/api/v1/system/backup/export` | 586 |
| POST | `/access/api/v1/system/backup/import` | 586 |
| GET | `/access/api/v1/system/federation` | 543 |
| POST | `/access/api/v1/system/federation` | 544 |
| POST | `/access/api/v1/system/federation/validate_server` | 546 |
| PUT | `/access/api/v1/system/federation/{federation_target_servername}/full_broadcast` | 546 |
| DELETE | `/access/api/v1/system/federation/{server_name}` | 545 |
| GET | `/access/api/v1/system/federation/{server_name}` | 544 |
| PATCH | `/access/api/v1/system/federation/{server_name}` | 545 |

### worker (12 endpoints)

| Method | Path | Page |
|--------|------|------|
| GET | `/worker/api/v1/actions` | 637 |
| POST | `/worker/api/v1/execute/{workerKey}` | 648 |
| GET | `/worker/api/v1/execution_history` | 644 |
| POST | `/worker/api/v1/rerun/<WORKER_KEY>[` | 649 |
| GET | `/worker/api/v1/system/liveness` | 644 |
| GET | `/worker/api/v1/system/readiness` | 644 |
| POST | `/worker/api/v1/test/[/{workerKey}]` | 641 |
| GET | `/worker/api/v1/workers` | 635 |
| POST | `/worker/api/v1/workers` | 630 |
| PUT | `/worker/api/v1/workers` | 638 |
| DELETE | `/worker/api/v1/workers/{workerKey}` | 647 |
| GET | `/worker/api/v1/workers/{workerKey}` | 636 |

### artifactory-artifacts (11 endpoints)

| Method | Path | Page |
|--------|------|------|
| GET | `/api/docker/docker-local/v2/_catalog` | 381 |
| GET | `/api/docker/{repo-key}/v2/_catalog` | 381 |
| GET | `/api/docker/{repo-key}/v2/{image` | 381 |
| GET | `/artifactory/api/cran/<repoKey>/move-archives` | 429 |
| GET | `/artifactory/api/vcs/downloadBranch/{repoKey}/{userOrg}/{repo}/{branch-name}` | 434 |
| GET | `/artifactory/api/vcs/downloadBranchFile/{repoKey}/{userOrg}/{repo}/{branch-name}!{file-path}` | 435 |
| GET | `/artifactory/api/vcs/downloadCommit/{repoKey}/{userOrg}/{repo}/{commitId}` | 435 |
| GET | `/artifactory/api/vcs/downloadRelease/{repoKey}/{userOrg}/{repo}/{release-name}` | 435 |
| GET | `/artifactory/api/vcs/downloadTag/{repoKey}/{userOrg}/{repo}/{tag-name}` | 434 |
| GET | `/artifactory/api/vcs/downloadTagFile/{repoKey}/{userOrg}/{repo}/{tag-name}!{file-path}` | 434 |

### access-integrations (9 endpoints)

| Method | Path | Page |
|--------|------|------|
| PUT | `/access/api/v1/aws/iam_role` | 580 |
| DELETE | `/access/api/v1/aws/iam_role/{username}` | 581 |
| GET | `/access/api/v1/aws/iam_role/{username}` | 581 |
| GET | `/access/api/v1/cert/ca` | 584 |
| GET | `/access/api/v1/cert/root` | 583 |
| PUT | `/access/api/v1/crowd` | 674 |
| GET | `/access/api/v1/crowd/settings` | 674 |
| GET | `/access/api/v1/httpsso` | 675 |
| PUT | `/access/api/v1/httpsso` | 675 |

### xray (9 endpoints)

| Method | Path | Page |
|--------|------|------|
| GET | `/xray/api/v1/curation/audit/packages` | 774 |
| GET | `/xray/api/v1/curation/condition_templates` | 778 |
| GET | `/xray/api/v1/curation/conditions` | 784 |
| POST | `/xray/api/v1/curation/conditions` | 789 |
| DELETE | `/xray/api/v1/curation/conditions/{condition_id}` | 794 |
| GET | `/xray/api/v1/curation/conditions/{condition_id}` | 788 |
| PUT | `/xray/api/v1/curation/conditions/{condition_id}` | 791 |
| GET | `/xray/api/v1/curation/waiver_requests` | 811 |
| POST | `/xray/api/v1/curation/waiver_requests` | 814 |

### event (7 endpoints)

| Method | Path | Page |
|--------|------|------|
| GET | `/event/api/v1/subscriptions` | 611 |
| POST | `/event/api/v1/subscriptions` | 613 |
| POST | `/event/api/v1/subscriptions/test` | 619 |
| DELETE | `/event/api/v1/subscriptions/{key}` | 618 |
| GET | `/event/api/v1/subscriptions/{key}` | 617 |
| PUT | `/event/api/v1/subscriptions/{key}` | 618 |
| GET | `/event/api/v1/troubleshooting` | 620 |

### jfconnect (7 endpoints)

| Method | Path | Page |
|--------|------|------|
| POST | `/jfconnect/api/v1/offline/register` | 684 |
| GET | `/jfconnect/api/v1/offline/start_register` | 683 |
| GET | `/jfconnect/api/v1/system/jpd_id` | 684 |
| GET | `/jfconnect/api/v1/system/liveness` | 685 |
| GET | `/jfconnect/api/v1/system/ping` | 685 |
| GET | `/jfconnect/api/v1/system/readiness` | 685 |
| GET | `/jfconnect/api/v1/system/service_id` | 684 |

### access-permissions (6 endpoints)

| Method | Path | Page |
|--------|------|------|
| GET | `/access/api/v2/permissions` | 523 |
| POST | `/access/api/v2/permissions` | 522 |
| DELETE | `/access/api/v2/permissions/{permission` | 525 |
| GET | `/access/api/v2/permissions/{permission` | 524 |
| PATCH | `/access/api/v2/permissions/{permission` | 526 |
| PUT | `/access/api/v2/permissions/{permission` | 526 |

### artifactory-storage (5 endpoints)

| Method | Path | Page |
|--------|------|------|
| PATCH | `/artifactory/api/metadata/libs-release-local/org/acme` | 138 |
| POST | `/artifactory/api/metadata_server/reindex` | 672 |
| DELETE | `/artifactory/api/storage/libs-release-local/ch/qos/logback/logback-classic/0.9.9` | 138 |
| PUT | `/artifactory/api/storage/libs-release-local/ch/qos/logback/logback-classic/0.9.9` | 137 |
| DELETE | `/artifactory/api/storage/{repoKey}{itemPath}` | 138 |

### bridge (5 endpoints)

| Method | Path | Page |
|--------|------|------|
| DELETE | `/bridge` | 627 |
| GET | `/bridge` | 627 |
| PATCH | `/bridge` | 624 |
| POST | `/bridge` | 624 |
| PUT | `/bridge` | 626 |

### <svc> (4 endpoints)

| Method | Path | Page |
|--------|------|------|
| POST | `/<svc>/api/v1/service_trust/pairing/{use-case}` | 541 |
| PUT | `/<svc>/api/v1/service_trust/pairing/{use-case}` | 541 |
| DELETE | `/<svc>/api/v1/service_trust/pairings/*` | 542 |
| GET | `/<svc>/api/v1/service_trust/pairings/{use-case}` | 542 |

### access-lifecycle (2 endpoints)

| Method | Path | Page |
|--------|------|------|
| PATCH | `/access/api/v2/lifecycle/` | 80 |
| POST | `/access/api/v2/stages/` | 73 |

### apptrust (2 endpoints)

| Method | Path | Page |
|--------|------|------|
| POST | `/apptrust/api/v1/applications/` | 15 |
| PATCH | `/apptrust/v1/applications/{application_key}` | 18 |

### evidence (2 endpoints)

| Method | Path | Page |
|--------|------|------|
| GET | `/evidence/api/v1/evidence` | 238 |
| POST | `/evidence/api/v1/evidence/prepare` | 231 |

### v1 (2 endpoints)

| Method | Path | Page |
|--------|------|------|
| GET | `/v1/resourceVersions` | 927 |
| GET | `/v1/resourceVersions/:id` | 929 |

### artifactory-replication (1 endpoints)

| Method | Path | Page |
|--------|------|------|
| POST | `/api/replication/libs-release-local/com/acme` | 124 |

### onemodel-graphql (1 endpoints)

| Method | Path | Page |
|--------|------|------|
| POST | `/onemodel/api/v1/graphql` | 182 |

### router (1 endpoints)

| Method | Path | Page |
|--------|------|------|
| GET | `/router/api/v1/system/health` | 686 |

### system (1 endpoints)

| Method | Path | Page |
|--------|------|------|
| GET | `/system/ping` | 582 |

### v2 (1 endpoints)

| Method | Path | Page |
|--------|------|------|
| GET | `/v2/projects` | 587 |

### {microservice_name} (1 endpoints)

| Method | Path | Page |
|--------|------|------|
| GET | `/{microservice_name}/api/v1/metrics` | 155 |

