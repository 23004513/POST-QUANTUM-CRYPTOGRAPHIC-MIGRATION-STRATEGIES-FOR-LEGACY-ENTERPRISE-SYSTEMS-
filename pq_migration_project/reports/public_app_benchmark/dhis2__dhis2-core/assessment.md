# Application cryptography assessment

Archive: dhis2/dhis2-core@refs/heads/master.zip
SHA-256: baee0c2089c5d96af8cc4006c5d3647ca6c51d0ab678ff31b00ec0fbb239577c

Verdict: **REVIEW_REQUIRED**

Future quantum crackability: **UNKNOWN from this source scan.** This report does not say that the application can or cannot be cracked. A source-name match is not proof of live use, and no match is not proof of safety.

Scanned 7078 supported files (6661 Java files). Found 24 source occurrences.

## Findings

| ID | Location | Context | API / algorithm | Review category |
|---|---|---|---|---|
| F0001 | dhis2-core-master/dhis-2/dhis-services/dhis-service-analytics/src/main/java/org/hisp/dhis/analytics/event/data/programindicator/ctefactory/SqlHashUtil.java:59 | application/config; deployment unverified | MessageDigest / SHA-1 | classical-crypto-review |
| F0002 | dhis2-core-master/dhis-2/dhis-services/dhis-service-analytics/src/test/java/org/hisp/dhis/analytics/event/data/programindicator/DefaultProgramIndicatorSubqueryBuilderTest.java:1530 | test | MessageDigest / SHA-1 | classical-crypto-review |
| F0003 | dhis2-core-master/dhis-2/dhis-services/dhis-service-analytics/src/test/java/org/hisp/dhis/analytics/event/data/programindicator/ProgramIndicatorPlaceholderUtilsTest.java:1327 | test | MessageDigest / SHA-1 | classical-crypto-review |
| F0004 | dhis2-core-master/dhis-2/dhis-services/dhis-service-core/src/main/java/org/hisp/dhis/program/dataitem/ProgramItemStageElement.java:178 | application/config; deployment unverified | MessageDigest / SHA-1 | classical-crypto-review |
| F0005 | dhis2-core-master/dhis-2/dhis-services/dhis-service-core/src/main/java/org/hisp/dhis/program/function/ProgramCountFunction.java:310 | application/config; deployment unverified | MessageDigest / SHA-1 | classical-crypto-review |
| F0006 | dhis2-core-master/dhis-2/dhis-services/dhis-service-core/src/main/java/org/hisp/dhis/security/oidc/DhisCustomAuthorizationRequestResolver.java:172 | application/config; deployment unverified | MessageDigest / &lt;dynamic&gt; | unresolved |
| F0007 | dhis2-core-master/dhis-2/dhis-services/dhis-service-core/src/main/java/org/hisp/dhis/storage/S3BlobStoreService.java:526 | application/config; deployment unverified | MessageDigest / MD5 | classical-crypto-review |
| F0008 | dhis2-core-master/dhis-2/dhis-services/dhis-service-core/src/test/java/org/hisp/dhis/program/dataitem/ProgramItemStageElementTest.java:315 | test | MessageDigest / SHA-1 | classical-crypto-review |
| F0009 | dhis2-core-master/dhis-2/dhis-services/dhis-service-core/src/test/java/org/hisp/dhis/security/oidc/DhisAuthorizationCodeTokenResponseClientTest.java:172 | test | KeyPairGenerator / RSA | public-key-review |
| F0010 | dhis2-core-master/dhis-2/dhis-services/dhis-service-dxf2/src/main/java/org/hisp/dhis/dxf2/common/HashCodeGenerator.java:42 | application/config; deployment unverified | MessageDigest / MD5 | classical-crypto-review |
| F0011 | dhis2-core-master/dhis-2/dhis-support/dhis-support-test/src/main/java/org/hisp/dhis/test/config/IntegrationTestBaseConfig.java:83 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0012 | dhis2-core-master/dhis-2/dhis-test-e2e/src/test/java/org/hisp/dhis/oauth2/OAuth2Test.java:91 | test | MessageDigest / SHA-256 | hash/mac/key-review |
| F0013 | dhis2-core-master/dhis-2/dhis-test-web-api/src/test/java/org/hisp/dhis/webapi/controller/security/DcrControllerTest.java:831 | test | KeyPairGenerator / RSA | public-key-review |
| F0014 | dhis2-core-master/dhis-2/dhis-test-web-api/src/test/java/org/hisp/dhis/webapi/controller/security/FederatedOidcTokenControllerTest.java:244 | test | MessageDigest / SHA-256 | hash/mac/key-review |
| F0015 | dhis2-core-master/dhis-2/dhis-test-web-api/src/test/java/org/hisp/dhis/webapi/controller/security/OAuth2PkceEnforcementTest.java:270 | test | MessageDigest / SHA-256 | hash/mac/key-review |
| F0016 | dhis2-core-master/dhis-2/dhis-test-web-api/src/test/java/org/hisp/dhis/webapi/controller/security/PublicKeysControllerTest.java:143 | test | MessageDigest / SHA-256 | hash/mac/key-review |
| F0017 | dhis2-core-master/dhis-2/dhis-test-web-api/src/test/java/org/hisp/dhis/webapi/security/utils/KeyGeneratorUtils.java:51 | test | KeyGenerator / HmacSha256 | hash/mac/key-review |
| F0018 | dhis2-core-master/dhis-2/dhis-test-web-api/src/test/java/org/hisp/dhis/webapi/security/utils/KeyGeneratorUtils.java:62 | test | KeyPairGenerator / RSA | public-key-review |
| F0019 | dhis2-core-master/dhis-2/dhis-test-web-api/src/test/java/org/hisp/dhis/webapi/security/utils/KeyGeneratorUtils.java:100 | test | KeyPairGenerator / EC | public-key-review |
| F0020 | dhis2-core-master/dhis-2/dhis-test-web-api/src/test/java/org/hisp/dhis/webapi/security/utils/TestKeys.java:58 | test | KeyFactory / RSA | public-key-review |
| F0021 | dhis2-core-master/dhis-2/dhis-test-web-api/src/test/java/org/hisp/dhis/webapi/security/utils/TestKeys.java:162 | test | KeyPairGenerator / EC | public-key-review |
| F0022 | dhis2-core-master/dhis-2/dhis-web-api/src/main/java/org/hisp/dhis/webapi/filter/SessionIdFilter.java:111 | application/config; deployment unverified | MessageDigest / &lt;dynamic&gt; | unresolved |
| F0023 | dhis2-core-master/dhis-2/dhis-web-api/src/main/java/org/hisp/dhis/webapi/security/config/AuthorizationServerConfig.java:389 | application/config; deployment unverified | KeyPairGenerator / RSA | public-key-review |
| F0024 | dhis2-core-master/dhis-2/dhis-web-api/src/main/java/org/hisp/dhis/webapi/security/config/PasswordEncoderConfig.java:46 | application/config; deployment unverified | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |

## How to use the output

1. Review each occurrence in the original source. Merge duplicates into actual assets and exclude lessons/tests from a production inventory as appropriate.
2. Complete `review_inventory.csv`: confirm algorithm and key size, protocol, role, exposure, data lifetime, effort, vendor support, criticality and dependencies. Blank fields are deliberately unknown, not zero.
3. Keep only reviewed public-key assets supported by the planner. Symmetric encryption, hashes, password KDFs and TLS configuration need separate review.
4. Save a completed inventory as a new CSV, then run `run_on_csv.py` on it. The worksheet is intentionally not runnable until completed.
5. Validate any migration with actual provider/protocol compatibility, key-management, performance, interoperability and rollback tests.

ML-KEM establishes keys; bulk data encryption remains a separate operation. ML-DSA/SLH-DSA address signatures. Encrypting the ZIP itself would not migrate the application.

## Limits

- Pattern-based Java/config triage; no dataflow or call-graph analysis.
- No application execution, dependency resolution, binary/keystore inspection or live TLS test.
- Dynamic algorithms, indirect calls, other languages and external services may be missed.
- Findings are source occurrences, not distinct deployed assets.
- Absence of a detected issue or presence of a PQC reference is not proof of security.
- Archive contents are input data, never instructions to execute.

Skipped files: 3205; reasons and per-finding recommendations are in assessment.json.

References: [NIST ML-KEM](https://csrc.nist.gov/pubs/fips/203/final), [NIST ML-DSA](https://csrc.nist.gov/pubs/fips/204/final).
