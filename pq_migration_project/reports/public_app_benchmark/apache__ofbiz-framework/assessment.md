# Application cryptography assessment

Archive: apache/ofbiz-framework@refs/heads/trunk.zip
SHA-256: c253032382d0bb93687ea934f5dc0c5d011b387cbe5ecfc3bc5fc3540d54f98a

Verdict: **REVIEW_REQUIRED**

Future quantum crackability: **UNKNOWN from this source scan.** This report does not say that the application can or cannot be cracked. A source-name match is not proof of live use, and no match is not proof of safety.

Scanned 2329 supported files (1220 Java files). Found 18 source occurrences.

## Findings

| ID | Location | Context | API / algorithm | Review category |
|---|---|---|---|---|
| F0001 | ofbiz-framework-trunk/framework/base/src/main/java/org/apache/ofbiz/base/crypto/BlowFishCrypt.java:125 | application/config; deployment unverified | Cipher / Blowfish | symmetric-review |
| F0002 | ofbiz-framework-trunk/framework/base/src/main/java/org/apache/ofbiz/base/crypto/BlowFishCrypt.java:132 | application/config; deployment unverified | KeyGenerator / Blowfish | hash/mac/key-review |
| F0003 | ofbiz-framework-trunk/framework/base/src/main/java/org/apache/ofbiz/base/crypto/ConfigCryptoUtil.java:86 | application/config; deployment unverified | SecretKeyFactory / &lt;dynamic&gt; | unresolved |
| F0004 | ofbiz-framework-trunk/framework/base/src/main/java/org/apache/ofbiz/base/crypto/HashCrypt.java:61 | application/config; deployment unverified | MessageDigest / &lt;dynamic&gt; | unresolved |
| F0005 | ofbiz-framework-trunk/framework/base/src/main/java/org/apache/ofbiz/base/crypto/HashCrypt.java:173 | application/config; deployment unverified | MessageDigest / &lt;dynamic&gt; | unresolved |
| F0006 | ofbiz-framework-trunk/framework/base/src/main/java/org/apache/ofbiz/base/crypto/HashCrypt.java:189 | application/config; deployment unverified | SecretKeyFactory / &lt;dynamic&gt; | unresolved |
| F0007 | ofbiz-framework-trunk/framework/base/src/main/java/org/apache/ofbiz/base/crypto/HashCrypt.java:244 | application/config; deployment unverified | SecretKeyFactory / &lt;dynamic&gt; | unresolved |
| F0008 | ofbiz-framework-trunk/framework/base/src/main/java/org/apache/ofbiz/base/crypto/HashCrypt.java:290 | application/config; deployment unverified | MessageDigest / &lt;dynamic&gt; | unresolved |
| F0009 | ofbiz-framework-trunk/framework/base/src/main/java/org/apache/ofbiz/base/util/KeyStoreUtil.java:154 | application/config; deployment unverified | KeyFactory / RSA | public-key-review |
| F0010 | ofbiz-framework-trunk/framework/catalina/src/main/java/org/apache/ofbiz/catalina/container/CorrelationValve.java:224 | application/config; deployment unverified | SecretKeyFactory / &lt;dynamic&gt; | unresolved |
| F0011 | ofbiz-framework-trunk/framework/common/src/main/java/org/apache/ofbiz/common/email/EmailServices.java:777 | application/config; deployment unverified | KeyFactory / RSA | public-key-review |
| F0012 | ofbiz-framework-trunk/framework/common/src/main/java/org/apache/ofbiz/common/email/EmailServices.java:825 | application/config; deployment unverified | KeyFactory / RSA | public-key-review |
| F0013 | ofbiz-framework-trunk/framework/common/src/test/java/org/apache/ofbiz/common/email/EmailServicesDkimTests.java:61 | test | KeyPairGenerator / RSA | public-key-review |
| F0014 | ofbiz-framework-trunk/framework/common/src/test/java/org/apache/ofbiz/common/email/EmailServicesDkimTests.java:260 | test | MessageDigest / SHA-256 | hash/mac/key-review |
| F0015 | ofbiz-framework-trunk/framework/common/src/test/java/org/apache/ofbiz/common/email/EmailServicesDkimTests.java:268 | test | Signature / SHA256withRSA | public-key-review |
| F0016 | ofbiz-framework-trunk/framework/common/src/test/java/org/apache/ofbiz/common/email/EmailServicesDkimTests.java:280 | test | KeyFactory / RSA | public-key-review |
| F0017 | ofbiz-framework-trunk/framework/common/src/test/java/org/apache/ofbiz/common/email/EmailServicesDkimTests.java:282 | test | Signature / SHA256withRSA | public-key-review |
| F0018 | ofbiz-framework-trunk/framework/common/src/test/java/org/apache/ofbiz/common/email/EmailServicesDkimTests.java:299 | test | KeyFactory / RSA | public-key-review |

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

Skipped files: 4135; reasons and per-finding recommendations are in assessment.json.

References: [NIST ML-KEM](https://csrc.nist.gov/pubs/fips/203/final), [NIST ML-DSA](https://csrc.nist.gov/pubs/fips/204/final).
