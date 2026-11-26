# Application cryptography assessment

Archive: jenkins-master.zip
SHA-256: b13a55700c6343646335ac5bf2bf098b68b2e56d939182fc15531c0c7e5d9b07

Verdict: **REVIEW_REQUIRED**

Future quantum crackability: **UNKNOWN from this source scan.** This report does not say that the application can or cannot be cracked. A source-name match is not proof of live use, and no match is not proof of safety.

Scanned 9657 supported files (1988 Java files). Found 43 source occurrences.

## Findings

| ID | Location | Context | API / algorithm | Review category |
|---|---|---|---|---|
| F0001 | jenkins-master/core/src/main/java/hudson/Util.java:667 | application/config; deployment unverified | MessageDigest / MD5 | classical-crypto-review |
| F0002 | jenkins-master/core/src/main/java/hudson/Util.java:700 | application/config; deployment unverified | MessageDigest / SHA-256 | hash/mac/key-review |
| F0003 | jenkins-master/core/src/main/java/hudson/Util.java:2043 | application/config; deployment unverified | MessageDigest / SHA-256 | hash/mac/key-review |
| F0004 | jenkins-master/core/src/main/java/hudson/cli/Connection.java:168 | application/config; deployment unverified | KeyPairGenerator / DH | public-key-review |
| F0005 | jenkins-master/core/src/main/java/hudson/cli/Connection.java:174 | application/config; deployment unverified | KeyFactory / DH | public-key-review |
| F0006 | jenkins-master/core/src/main/java/hudson/cli/Connection.java:176 | application/config; deployment unverified | KeyFactory / DH | public-key-review |
| F0007 | jenkins-master/core/src/main/java/hudson/cli/Connection.java:178 | application/config; deployment unverified | KeyPairGenerator / DH | public-key-review |
| F0008 | jenkins-master/core/src/main/java/hudson/cli/Connection.java:186 | application/config; deployment unverified | KeyAgreement / DH | public-key-review |
| F0009 | jenkins-master/core/src/main/java/hudson/cli/Connection.java:200 | application/config; deployment unverified | Cipher / &lt;dynamic&gt; | unresolved |
| F0010 | jenkins-master/core/src/main/java/hudson/cli/Connection.java:204 | application/config; deployment unverified | Cipher / &lt;dynamic&gt; | unresolved |
| F0011 | jenkins-master/core/src/main/java/hudson/cli/Connection.java:249 | application/config; deployment unverified | Signature / &lt;dynamic&gt; | unresolved |
| F0012 | jenkins-master/core/src/main/java/hudson/cli/Connection.java:262 | application/config; deployment unverified | KeyFactory / &lt;dynamic&gt; | unresolved |
| F0013 | jenkins-master/core/src/main/java/hudson/cli/Connection.java:265 | application/config; deployment unverified | Signature / &lt;dynamic&gt; | unresolved |
| F0014 | jenkins-master/core/src/main/java/hudson/model/UpdateCenter.java:1330 | application/config; deployment unverified | MessageDigest / SHA-1 | classical-crypto-review |
| F0015 | jenkins-master/core/src/main/java/hudson/model/UpdateCenter.java:1331 | application/config; deployment unverified | MessageDigest / SHA-256 | hash/mac/key-review |
| F0016 | jenkins-master/core/src/main/java/hudson/model/UpdateCenter.java:1332 | application/config; deployment unverified | MessageDigest / SHA-512 | hash/mac/key-review |
| F0017 | jenkins-master/core/src/main/java/hudson/model/UpdateCenter.java:1879 | application/config; deployment unverified | MessageDigest / SHA-1 | classical-crypto-review |
| F0018 | jenkins-master/core/src/main/java/hudson/model/UpdateCenter.java:1895 | application/config; deployment unverified | MessageDigest / SHA-256 | hash/mac/key-review |
| F0019 | jenkins-master/core/src/main/java/hudson/model/UpdateCenter.java:1911 | application/config; deployment unverified | MessageDigest / SHA-512 | hash/mac/key-review |
| F0020 | jenkins-master/core/src/main/java/hudson/model/UsageStatistics.java:136 | application/config; deployment unverified | KeyFactory / RSA | public-key-review |
| F0021 | jenkins-master/core/src/main/java/hudson/model/UsageStatistics.java:256 | application/config; deployment unverified | KeyGenerator / &lt;dynamic&gt; | unresolved |
| F0022 | jenkins-master/core/src/main/java/hudson/model/UsageStatistics.java:308 | application/config; deployment unverified | Cipher / RSA | public-key-review |
| F0023 | jenkins-master/core/src/main/java/hudson/scheduler/Hash.java:82 | application/config; deployment unverified | MessageDigest / MD5 | classical-crypto-review |
| F0024 | jenkins-master/core/src/main/java/hudson/security/HudsonPrivateSecurityRealm.java:1101 | application/config; deployment unverified | SecretKeyFactory / &lt;dynamic&gt; | unresolved |
| F0025 | jenkins-master/core/src/main/java/hudson/security/csrf/DefaultCrumbIssuer.java:100 | application/config; deployment unverified | MessageDigest / SHA-256 | hash/mac/key-review |
| F0026 | jenkins-master/core/src/main/java/hudson/util/ConsistentHash.java:323 | application/config; deployment unverified | MessageDigest / SHA-256 | hash/mac/key-review |
| F0027 | jenkins-master/core/src/main/java/hudson/util/Protector.java:101 | application/config; deployment unverified | KeyGenerator / &lt;dynamic&gt; | unresolved |
| F0028 | jenkins-master/core/src/main/java/hudson/util/Secret.java:238 | application/config; deployment unverified | Cipher / &lt;dynamic&gt; | unresolved |
| F0029 | jenkins-master/core/src/main/java/hudson/util/Secret.java:239 | application/config; deployment unverified | Cipher / &lt;dynamic&gt; | unresolved |
| F0030 | jenkins-master/core/src/main/java/jenkins/security/HMACConfidentialKey.java:118 | application/config; deployment unverified | Mac / &lt;dynamic&gt; | unresolved |
| F0031 | jenkins-master/core/src/main/java/jenkins/security/HMACConfidentialKey.java:134 | application/config; deployment unverified | KeyGenerator / &lt;dynamic&gt; | unresolved |
| F0032 | jenkins-master/core/src/main/java/jenkins/security/RSAConfidentialKey.java:81 | application/config; deployment unverified | KeyPairGenerator / RSA | public-key-review |
| F0033 | jenkins-master/core/src/main/java/jenkins/security/RSAConfidentialKey.java:88 | application/config; deployment unverified | KeyFactory / RSA | public-key-review |
| F0034 | jenkins-master/core/src/main/java/jenkins/security/RSADigitalSignatureConfidentialKey.java:53 | application/config; deployment unverified | Signature / &lt;dynamic&gt; | unresolved |
| F0035 | jenkins-master/core/src/main/java/jenkins/security/apitoken/ApiTokenStore.java:252 | application/config; deployment unverified | MessageDigest / &lt;dynamic&gt; | unresolved |
| F0036 | jenkins-master/core/src/main/java/jenkins/util/JSONSignatureValidator.java:99 | application/config; deployment unverified | MessageDigest / SHA-512 | hash/mac/key-review |
| F0037 | jenkins-master/core/src/main/java/jenkins/util/JSONSignatureValidator.java:100 | application/config; deployment unverified | Signature / SHA512withRSA | public-key-review |
| F0038 | jenkins-master/core/src/main/java/jenkins/util/JSONSignatureValidator.java:120 | application/config; deployment unverified | MessageDigest / SHA1 | classical-crypto-review |
| F0039 | jenkins-master/core/src/main/java/jenkins/util/JSONSignatureValidator.java:121 | application/config; deployment unverified | Signature / SHA1withRSA | public-key-review |
| F0040 | jenkins-master/core/src/test/java/hudson/security/HudsonPrivateSecurityRealmTest.java:138 | test | SecretKeyFactory / PBKDF2WithHmacSHA512 | password-storage-review |
| F0041 | jenkins-master/core/src/test/java/hudson/security/HudsonPrivateSecurityRealmTest.java:151 | test | SecretKeyFactory / PBKDF2WithHmacSHA512 | password-storage-review |
| F0042 | jenkins-master/core/src/test/java/jenkins/security/RSADigitalSignatureConfidentialKeyTest.java:50 | test | Signature / SHA256withRSA | public-key-review |
| F0043 | jenkins-master/test/src/test/java/hudson/model/UsageStatisticsTest.java:113 | test | KeyFactory / RSA | public-key-review |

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

Skipped files: 2891; reasons and per-finding recommendations are in assessment.json.

References: [NIST ML-KEM](https://csrc.nist.gov/pubs/fips/203/final), [NIST ML-DSA](https://csrc.nist.gov/pubs/fips/204/final).

# Application-specific migration roadmap

Work packages group same-file, same-family, same-purpose findings. Deployment and asset boundaries need confirmation. Lessons/examples/tests are separate from production candidates. QES and dates require verified inventory; use the existing CSV planner.

Only evidenced direct local key flow creates prerequisite edges. Cross-file calls, aliases, dynamic dispatch and external dependencies need confirmation.

## Provisional migration priority

No confirmed production PQ migration candidates

A source ZIP alone cannot confirm production deployment. Possible candidates are provisional; empty confirmed scope is not a safety verdict.

Source-only policy v1: keep scopes separate. Within each scope, known classical public-key operations with an identifiable purpose precede key-lifecycle investigation, while unresolved algorithms remain unranked pending confirmation. Within the same class, directly annotated endpoint methods precede calls without that clue. These are investigation/migration preparation priorities, not measured risk. Promote prerequisites to the earliest dependent tier and order them first. Equal evidence stays tied. Filenames and occurrence counts never break ties. No criticality, retention, internet exposure, effort, QES or dates are inferred.

### possible production candidates

- **Priority 1 — tied; relative priority needs confirmation — M002**: Key agreement: DH. Locations: jenkins-master/core/src/main/java/hudson/cli/Connection.java:186
  Reason: Known classical public-key algorithm with an identifiable key agreement purpose.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Evaluate a supported ML-KEM-based or hybrid protocol; confirm protocol and provider support first.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 1 — tied; relative priority needs confirmation — M005**: Rsa encryption or wrapping: RSA. Locations: jenkins-master/core/src/main/java/hudson/model/UsageStatistics.java:308
  Reason: Known classical public-key algorithm with an identifiable RSA encryption or wrapping purpose.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Evaluate an envelope redesign using supported ML-KEM key establishment and authenticated symmetric encryption; ML-KEM does not directly encrypt data.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 1 — tied; relative priority needs confirmation — M014**: Signature: SHA1withRSA, SHA512withRSA. Locations: jenkins-master/core/src/main/java/jenkins/util/JSONSignatureValidator.java:100; jenkins-master/core/src/main/java/jenkins/util/JSONSignatureValidator.java:121
  Reason: Known classical public-key algorithm with an identifiable signature purpose.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Evaluate ML-DSA or SLH-DSA only where the signature protocol and all verifiers support it; no direct string substitution.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 2 — tied; relative priority needs confirmation — M003**: Key lifecycle: DH. Locations: jenkins-master/core/src/main/java/hudson/cli/Connection.java:168; jenkins-master/core/src/main/java/hudson/cli/Connection.java:174; jenkins-master/core/src/main/java/hudson/cli/Connection.java:176; jenkins-master/core/src/main/java/hudson/cli/Connection.java:178
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 2 — tied; relative priority needs confirmation — M006**: Key lifecycle: RSA. Locations: jenkins-master/core/src/main/java/hudson/model/UsageStatistics.java:136
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 2 — tied; relative priority needs confirmation — M011**: Key lifecycle: RSA. Locations: jenkins-master/core/src/main/java/jenkins/security/RSAConfidentialKey.java:81; jenkins-master/core/src/main/java/jenkins/security/RSAConfidentialKey.java:88
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority needs confirmation — M001**: Resolve algorithm: &lt;dynamic&gt;. Locations: jenkins-master/core/src/main/java/hudson/cli/Connection.java:200; jenkins-master/core/src/main/java/hudson/cli/Connection.java:204; jenkins-master/core/src/main/java/hudson/cli/Connection.java:249; jenkins-master/core/src/main/java/hudson/cli/Connection.java:262; jenkins-master/core/src/main/java/hudson/cli/Connection.java:265
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority needs confirmation — M004**: Resolve algorithm: &lt;dynamic&gt;. Locations: jenkins-master/core/src/main/java/hudson/model/UsageStatistics.java:256
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority needs confirmation — M007**: Resolve algorithm: &lt;dynamic&gt;. Locations: jenkins-master/core/src/main/java/hudson/security/HudsonPrivateSecurityRealm.java:1101
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority needs confirmation — M008**: Resolve algorithm: &lt;dynamic&gt;. Locations: jenkins-master/core/src/main/java/hudson/util/Protector.java:101
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority needs confirmation — M009**: Resolve algorithm: &lt;dynamic&gt;. Locations: jenkins-master/core/src/main/java/hudson/util/Secret.java:238; jenkins-master/core/src/main/java/hudson/util/Secret.java:239
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority needs confirmation — M010**: Resolve algorithm: &lt;dynamic&gt;. Locations: jenkins-master/core/src/main/java/jenkins/security/HMACConfidentialKey.java:118; jenkins-master/core/src/main/java/jenkins/security/HMACConfidentialKey.java:134
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority needs confirmation — M012**: Resolve algorithm: &lt;dynamic&gt;. Locations: jenkins-master/core/src/main/java/jenkins/security/RSADigitalSignatureConfidentialKey.java:53
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority needs confirmation — M013**: Resolve algorithm: &lt;dynamic&gt;. Locations: jenkins-master/core/src/main/java/jenkins/security/apitoken/ApiTokenStore.java:252
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

### lessons/examples

No tasks in this scope.

### tests

- **Priority 1 — provisional — M015**: Signature: SHA256withRSA. Locations: jenkins-master/core/src/test/java/jenkins/security/RSADigitalSignatureConfidentialKeyTest.java:50
  Reason: Known classical public-key algorithm with an identifiable signature purpose.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Evaluate ML-DSA or SLH-DSA only where the signature protocol and all verifiers support it; no direct string substitution.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — provisional — M016**: Key lifecycle: RSA. Locations: jenkins-master/test/src/test/java/hudson/model/UsageStatisticsTest.java:113
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

Configuration clues are archive-level context only. No link to a particular task or effective deployment is established, so they do not increase priority.

## M001: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: Cipher is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- jenkins-master/core/src/main/java/hudson/cli/Connection.java:200 — &lt;dynamic&gt; / Cipher; method: encryptConnection
<pre>199:     public Connection encryptConnection(SecretKey sessionKey, String algorithm) throws IOException, GeneralSecurityException {
200:         Cipher cout = Cipher.getInstance(algorithm);
201:         cout.init(Cipher.ENCRYPT_MODE, sessionKey, createIv(sessionKey));
202:         CipherOutputStream o = new CipherOutputStream(out, cout);</pre>
- jenkins-master/core/src/main/java/hudson/cli/Connection.java:204 — &lt;dynamic&gt; / Cipher; method: encryptConnection
<pre>203: 
204:         Cipher cin = Cipher.getInstance(algorithm);
205:         cin.init(Cipher.DECRYPT_MODE, sessionKey, createIv(sessionKey));
206:         CipherInputStream i = new CipherInputStream(in, cin);</pre>
- jenkins-master/core/src/main/java/hudson/cli/Connection.java:249 — &lt;dynamic&gt; / Signature; method: proveIdentity
<pre>248: 
249:         Signature sig = Signature.getInstance(&quot;[redacted]&quot; + algorithm);
250:         sig.initSign(key.getPrivate());
251:         sig.update(key.getPublic().getEncoded());</pre>
- jenkins-master/core/src/main/java/hudson/cli/Connection.java:262 — &lt;dynamic&gt; / KeyFactory; method: verifyIdentity
<pre>261:             String serverKeyAlgorithm = readUTF();
262:             PublicKey spk = KeyFactory.getInstance(serverKeyAlgorithm).generatePublic(readKey());
263: 
264:                                                 </pre>
- jenkins-master/core/src/main/java/hudson/cli/Connection.java:265 — &lt;dynamic&gt; / Signature; method: verifyIdentity
<pre>264:                                                 
265:             Signature sig = Signature.getInstance(&quot;[redacted]&quot; + serverKeyAlgorithm);
266:             sig.initVerify(spk);
267:             sig.update(spk.getEncoded());</pre>

### Components to change

- Review and adapt these evidenced components: jenkins-master/core/src/main/java/hudson/cli/Connection.java:200 (Cipher, method encryptConnection); jenkins-master/core/src/main/java/hudson/cli/Connection.java:204 (Cipher, method encryptConnection); jenkins-master/core/src/main/java/hudson/cli/Connection.java:249 (Signature, method proveIdentity); jenkins-master/core/src/main/java/hudson/cli/Connection.java:262 (KeyFactory, method verifyIdentity); jenkins-master/core/src/main/java/hudson/cli/Connection.java:265 (Signature, method verifyIdentity)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for jenkins-master/core/src/main/java/hudson/cli/Connection.java:200 (Cipher, method encryptConnection); jenkins-master/core/src/main/java/hudson/cli/Connection.java:204 (Cipher, method encryptConnection); jenkins-master/core/src/main/java/hudson/cli/Connection.java:249 (Signature, method proveIdentity); jenkins-master/core/src/main/java/hudson/cli/Connection.java:262 (KeyFactory, method verifyIdentity); jenkins-master/core/src/main/java/hudson/cli/Connection.java:265 (Signature, method verifyIdentity). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M002: Key agreement: DH

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: high for API purpose; runtime use unverified. Evidence: KeyAgreement.getInstance establishes shared key material.
Replacement: Evaluate a supported ML-KEM-based or hybrid protocol; confirm protocol and provider support first.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- jenkins-master/core/src/main/java/hudson/cli/Connection.java:186 — DH / KeyAgreement; method: diffieHellman
<pre>185: 
186:         KeyAgreement ka = KeyAgreement.getInstance(&quot;DH&quot;);
187:         ka.init(keyPair.getPrivate());
188:         ka.doPhase(otherHalf, true);</pre>

### Components to change

- Review and adapt these evidenced components: jenkins-master/core/src/main/java/hudson/cli/Connection.java:186 (KeyAgreement, method diffieHellman)
- Redesign the evidenced key-agreement calls and peer handshake/KDF integration.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for jenkins-master/core/src/main/java/hudson/cli/Connection.java:186 (KeyAgreement, method diffieHellman). Establish current behavior before changing these calls.
- Test two-peer shared-key establishment and authenticated negotiation, invalid encapsulations, downgrade rejection and interoperability.
- Regression-test session resumption, timeouts, key rotation, latency and rollback.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M003: Key lifecycle: DH

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- jenkins-master/core/src/main/java/hudson/cli/Connection.java:168 — DH / KeyPairGenerator; method: diffieHellman
<pre>167: 
168:             KeyPairGenerator dh = KeyPairGenerator.getInstance(&quot;DH&quot;);
169:             dh.initialize(paramGen.generateParameters().getParameterSpec(DHParameterSpec.class));
170:             keyPair = dh.generateKeyPair();</pre>
- jenkins-master/core/src/main/java/hudson/cli/Connection.java:174 — DH / KeyFactory; method: diffieHellman
<pre>173:             writeKey(keyPair.getPublic());
174:             otherHalf = KeyFactory.getInstance(&quot;DH&quot;).generatePublic(readKey());
175:         } else {
176:             otherHalf = KeyFactory.getInstance(&quot;[redacted]&quot;).generatePublic(readKey());</pre>
- jenkins-master/core/src/main/java/hudson/cli/Connection.java:176 — DH / KeyFactory; method: diffieHellman
<pre>175:         } else {
176:             otherHalf = KeyFactory.getInstance(&quot;DH&quot;).generatePublic(readKey());
177: 
178:             KeyPairGenerator keyPairGen = KeyPairGenerator.getInstance(&quot;[redacted]&quot;);</pre>
- jenkins-master/core/src/main/java/hudson/cli/Connection.java:178 — DH / KeyPairGenerator; method: diffieHellman
<pre>177: 
178:             KeyPairGenerator keyPairGen = KeyPairGenerator.getInstance(&quot;DH&quot;);
179:             keyPairGen.initialize(((DHPublicKey) otherHalf).getParams());
180:             keyPair = keyPairGen.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: jenkins-master/core/src/main/java/hudson/cli/Connection.java:168 (KeyPairGenerator, method diffieHellman); jenkins-master/core/src/main/java/hudson/cli/Connection.java:174 (KeyFactory, method diffieHellman); jenkins-master/core/src/main/java/hudson/cli/Connection.java:176 (KeyFactory, method diffieHellman); jenkins-master/core/src/main/java/hudson/cli/Connection.java:178 (KeyPairGenerator, method diffieHellman)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for jenkins-master/core/src/main/java/hudson/cli/Connection.java:168 (KeyPairGenerator, method diffieHellman); jenkins-master/core/src/main/java/hudson/cli/Connection.java:174 (KeyFactory, method diffieHellman); jenkins-master/core/src/main/java/hudson/cli/Connection.java:176 (KeyFactory, method diffieHellman); jenkins-master/core/src/main/java/hudson/cli/Connection.java:178 (KeyPairGenerator, method diffieHellman). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M004: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: KeyGenerator is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- jenkins-master/core/src/main/java/hudson/model/UsageStatistics.java:256 — &lt;dynamic&gt; / KeyGenerator; method: CombinedCipherOutputStream
<pre>255:             String keyAlgorithm = getKeyAlgorithm(algorithm);
256:             SecretKey symKey = KeyGenerator.getInstance(keyAlgorithm).generateKey();
257: 
258:                                                                               </pre>

### Components to change

- Review and adapt these evidenced components: jenkins-master/core/src/main/java/hudson/model/UsageStatistics.java:256 (KeyGenerator, method CombinedCipherOutputStream)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for jenkins-master/core/src/main/java/hudson/model/UsageStatistics.java:256 (KeyGenerator, method CombinedCipherOutputStream). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M005: Rsa encryption or wrapping: RSA

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: medium; operation mode needs confirmation. Evidence: Cipher requests RSA; encrypt/decrypt/wrap role must be checked.
Replacement: Evaluate an envelope redesign using supported ML-KEM key establishment and authenticated symmetric encryption; ML-KEM does not directly encrypt data.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- jenkins-master/core/src/main/java/hudson/model/UsageStatistics.java:308 — RSA / Cipher; method: toCipher
<pre>307:     private static Cipher toCipher(RSAKey key, int mode) throws GeneralSecurityException {
308:         Cipher cipher = Cipher.getInstance(&quot;RSA&quot;);
309:         cipher.init(mode, (Key) key);
310:         return cipher;</pre>

### Components to change

- Review and adapt these evidenced components: jenkins-master/core/src/main/java/hudson/model/UsageStatistics.java:308 (Cipher, method toCipher)
- Inspect encrypt/decrypt/wrap mode at the evidenced Cipher calls.
- Version ciphertext/envelope formats and adapt key wrapping/unwrapping consumers.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for jenkins-master/core/src/main/java/hudson/model/UsageStatistics.java:308 (Cipher, method toCipher). Establish current behavior before changing these calls.
- Round-trip representative payload sizes; reject altered ciphertext, invalid keys and invalid encapsulations.
- Test legacy ciphertext recovery, format-version handling, key rotation and rollback without data loss.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M006: Key lifecycle: RSA

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- jenkins-master/core/src/main/java/hudson/model/UsageStatistics.java:136 — RSA / KeyFactory; method: getKey
<pre>135:             if (key == null) {
136:                 KeyFactory keyFactory = KeyFactory.getInstance(&quot;RSA&quot;);
137:                 key = (RSAPublicKey) keyFactory.generatePublic(new X509EncodedKeySpec(Util.fromHexString(keyImage)));
138:             }</pre>

### Components to change

- Review and adapt these evidenced components: jenkins-master/core/src/main/java/hudson/model/UsageStatistics.java:136 (KeyFactory, method getKey)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for jenkins-master/core/src/main/java/hudson/model/UsageStatistics.java:136 (KeyFactory, method getKey). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M007: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: SecretKeyFactory is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- jenkins-master/core/src/main/java/hudson/security/HudsonPrivateSecurityRealm.java:1101 — &lt;dynamic&gt; / SecretKeyFactory; method: generateSecretKey
<pre>1100:         private static byte[] generateSecretKey(PBEKeySpec spec) throws NoSuchAlgorithmException, InvalidKeySpecException {
1101:             SecretKeyFactory secretKeyFactory = SecretKeyFactory.getInstance(PBKDF2_ALGORITHM);
1102:             return secretKeyFactory.generateSecret(spec).getEncoded();
1103:         }</pre>

### Components to change

- Review and adapt these evidenced components: jenkins-master/core/src/main/java/hudson/security/HudsonPrivateSecurityRealm.java:1101 (SecretKeyFactory, method generateSecretKey)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for jenkins-master/core/src/main/java/hudson/security/HudsonPrivateSecurityRealm.java:1101 (SecretKeyFactory, method generateSecretKey). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M008: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: KeyGenerator is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- jenkins-master/core/src/main/java/hudson/util/Protector.java:101 — &lt;dynamic&gt; / KeyGenerator; method: Needs confirmation
<pre>100:         try {
101:             final KeyGenerator instance = KeyGenerator.getInstance(ALGORITHM);
102:             KEY = instance.generateKey();
103:         } catch (NoSuchAlgorithmException e) {</pre>

### Components to change

- Review and adapt these evidenced components: jenkins-master/core/src/main/java/hudson/util/Protector.java:101 (KeyGenerator, method Needs confirmation)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for jenkins-master/core/src/main/java/hudson/util/Protector.java:101 (KeyGenerator, method Needs confirmation). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M009: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: Cipher is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- jenkins-master/core/src/main/java/hudson/util/Secret.java:238 — &lt;dynamic&gt; / Cipher; method: getCipher
<pre>237:     public static Cipher getCipher(String algorithm) throws GeneralSecurityException {
238:         return PROVIDER != null ? Cipher.getInstance(algorithm, PROVIDER)
239:                                 : Cipher.getInstance(algorithm);
240:     }</pre>
- jenkins-master/core/src/main/java/hudson/util/Secret.java:239 — &lt;dynamic&gt; / Cipher; method: getCipher
<pre>238:         return PROVIDER != null ? Cipher.getInstance(algorithm, PROVIDER)
239:                                 : Cipher.getInstance(algorithm);
240:     }
241: </pre>

### Components to change

- Review and adapt these evidenced components: jenkins-master/core/src/main/java/hudson/util/Secret.java:238 (Cipher, method getCipher); jenkins-master/core/src/main/java/hudson/util/Secret.java:239 (Cipher, method getCipher)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for jenkins-master/core/src/main/java/hudson/util/Secret.java:238 (Cipher, method getCipher); jenkins-master/core/src/main/java/hudson/util/Secret.java:239 (Cipher, method getCipher). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M010: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: Mac is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- jenkins-master/core/src/main/java/jenkins/security/HMACConfidentialKey.java:118 — &lt;dynamic&gt; / Mac; method: createMac
<pre>117:         try {
118:             Mac mac = Mac.getInstance(ALGORITHM);
119:             mac.init(getKey());
120:             return mac;</pre>
- jenkins-master/core/src/main/java/jenkins/security/HMACConfidentialKey.java:134 — &lt;dynamic&gt; / KeyGenerator; method: getKey
<pre>133:                 if (encoded == null) {
134:                     KeyGenerator kg = KeyGenerator.getInstance(ALGORITHM);
135:                     SecretKey key = kg.generateKey();
136:                     store(encoded = key.getEncoded());</pre>

### Components to change

- Review and adapt these evidenced components: jenkins-master/core/src/main/java/jenkins/security/HMACConfidentialKey.java:118 (Mac, method createMac); jenkins-master/core/src/main/java/jenkins/security/HMACConfidentialKey.java:134 (KeyGenerator, method getKey)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for jenkins-master/core/src/main/java/jenkins/security/HMACConfidentialKey.java:118 (Mac, method createMac); jenkins-master/core/src/main/java/jenkins/security/HMACConfidentialKey.java:134 (KeyGenerator, method getKey). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M011: Key lifecycle: RSA

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- jenkins-master/core/src/main/java/jenkins/security/RSAConfidentialKey.java:81 — RSA / KeyPairGenerator; method: getPrivateKey
<pre>80:                 if (payload == null) {
81:                     KeyPairGenerator gen = KeyPairGenerator.getInstance(&quot;RSA&quot;);
82:                     gen.initialize(2048, cs.secureRandom());                                               
83:                     KeyPair keys = gen.generateKeyPair();</pre>
- jenkins-master/core/src/main/java/jenkins/security/RSAConfidentialKey.java:88 — RSA / KeyFactory; method: getPrivateKey
<pre>87:                 } else {
88:                     KeyFactory keyFactory = KeyFactory.getInstance(&quot;RSA&quot;);
89:                     priv = (RSAPrivateKey) keyFactory.generatePrivate(new PKCS8EncodedKeySpec(payload));
90: </pre>

### Components to change

- Review and adapt these evidenced components: jenkins-master/core/src/main/java/jenkins/security/RSAConfidentialKey.java:81 (KeyPairGenerator, method getPrivateKey); jenkins-master/core/src/main/java/jenkins/security/RSAConfidentialKey.java:88 (KeyFactory, method getPrivateKey)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for jenkins-master/core/src/main/java/jenkins/security/RSAConfidentialKey.java:81 (KeyPairGenerator, method getPrivateKey); jenkins-master/core/src/main/java/jenkins/security/RSAConfidentialKey.java:88 (KeyFactory, method getPrivateKey). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M012: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: Signature is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- jenkins-master/core/src/main/java/jenkins/security/RSADigitalSignatureConfidentialKey.java:53 — &lt;dynamic&gt; / Signature; method: sign
<pre>52:             RSAPrivateKey key = getPrivateKey();
53:             Signature sig = Signature.getInstance(SIGNING_ALGORITHM + &quot;[redacted]&quot; + key.getAlgorithm());
54:             sig.initSign(key);
55:             sig.update(msg.getBytes(StandardCharsets.UTF_8));</pre>

### Components to change

- Review and adapt these evidenced components: jenkins-master/core/src/main/java/jenkins/security/RSADigitalSignatureConfidentialKey.java:53 (Signature, method sign)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for jenkins-master/core/src/main/java/jenkins/security/RSADigitalSignatureConfidentialKey.java:53 (Signature, method sign). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M013: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: MessageDigest is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- jenkins-master/core/src/main/java/jenkins/security/apitoken/ApiTokenStore.java:252 — &lt;dynamic&gt; / MessageDigest; method: Needs confirmation
<pre>251:         try {
252:             digest = MessageDigest.getInstance(HASH_ALGORITHM);
253:         } catch (NoSuchAlgorithmException e) {
254:             throw new AssertionError(&quot;[redacted]&quot; + HASH_ALGORITHM + &quot;[redacted]&quot;, e);</pre>

### Components to change

- Review and adapt these evidenced components: jenkins-master/core/src/main/java/jenkins/security/apitoken/ApiTokenStore.java:252 (MessageDigest, method Needs confirmation)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for jenkins-master/core/src/main/java/jenkins/security/apitoken/ApiTokenStore.java:252 (MessageDigest, method Needs confirmation). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M014: Signature: SHA1withRSA, SHA512withRSA

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: high for API purpose; runtime use unverified. Evidence: Signature.getInstance is a signing/verification API.
Replacement: Evaluate ML-DSA or SLH-DSA only where the signature protocol and all verifiers support it; no direct string substitution.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- jenkins-master/core/src/main/java/jenkins/util/JSONSignatureValidator.java:100 — SHA512withRSA / Signature; method: verifySignature
<pre>99:                 MessageDigest digest = MessageDigest.getInstance(&quot;[redacted]&quot;);
100:                 Signature sig = Signature.getInstance(&quot;SHA512withRSA&quot;);
101:                 sig.initVerify(certs.getFirst());
102:                 resultSha512 = checkSpecificSignature(o, signature, digest, &quot;[redacted]&quot;, sig, &quot;[redacted]&quot;, &quot;[redacted]&quot;);</pre>
- jenkins-master/core/src/main/java/jenkins/util/JSONSignatureValidator.java:121 — SHA1withRSA / Signature; method: verifySignature
<pre>120:             MessageDigest digest = MessageDigest.getInstance(&quot;[redacted]&quot;);
121:             Signature sig = Signature.getInstance(&quot;SHA1withRSA&quot;);
122:             sig.initVerify(certs.getFirst());
123:             FormValidation resultSha1 = checkSpecificSignature(o, signature, digest, &quot;[redacted]&quot;, sig, &quot;[redacted]&quot;, &quot;[redacted]&quot;);</pre>

### Components to change

- Review and adapt these evidenced components: jenkins-master/core/src/main/java/jenkins/util/JSONSignatureValidator.java:100 (Signature, method verifySignature); jenkins-master/core/src/main/java/jenkins/util/JSONSignatureValidator.java:121 (Signature, method verifySignature)
- Update the evidenced signature creation/verification calls and their key-loading interfaces.
- Version signature encodings and coordinate signing and verifying consumers.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for jenkins-master/core/src/main/java/jenkins/util/JSONSignatureValidator.java:100 (Signature, method verifySignature); jenkins-master/core/src/main/java/jenkins/util/JSONSignatureValidator.java:121 (Signature, method verifySignature). Establish current behavior before changing these calls.
- Sign and verify representative payloads with the proposed provider; reject modified payloads, signatures and wrong keys.
- Test existing signature verification during transition, unsupported algorithm rejection, key rotation, payload sizes and latency.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M015: Signature: SHA256withRSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: high for API purpose; runtime use unverified. Evidence: Signature.getInstance is a signing/verification API.
Replacement: Evaluate ML-DSA or SLH-DSA only where the signature protocol and all verifiers support it; no direct string substitution.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- jenkins-master/core/src/test/java/jenkins/security/RSADigitalSignatureConfidentialKeyTest.java:50 — SHA256withRSA / Signature; method: Needs confirmation
<pre>49: 
50:         Signature sig = Signature.getInstance(&quot;SHA256withRSA&quot;);
51:         sig.initVerify(key.getPublicKey());
52:         sig.update(plainText.getBytes(StandardCharsets.UTF_8));</pre>

### Components to change

- Review and adapt these evidenced components: jenkins-master/core/src/test/java/jenkins/security/RSADigitalSignatureConfidentialKeyTest.java:50 (Signature, method Needs confirmation)
- Update the evidenced signature creation/verification calls and their key-loading interfaces.
- Version signature encodings and coordinate signing and verifying consumers.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for jenkins-master/core/src/test/java/jenkins/security/RSADigitalSignatureConfidentialKeyTest.java:50 (Signature, method Needs confirmation). Establish current behavior before changing these calls.
- Sign and verify representative payloads with the proposed provider; reject modified payloads, signatures and wrong keys.
- Test existing signature verification during transition, unsupported algorithm rejection, key rotation, payload sizes and latency.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M016: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- jenkins-master/test/src/test/java/hudson/model/UsageStatisticsTest.java:113 — RSA / KeyFactory; method: Needs confirmation
<pre>112: 
113:         KeyFactory keyFactory = KeyFactory.getInstance(&quot;RSA&quot;);
114:         RSAPrivateKey priv = (RSAPrivateKey) keyFactory.generatePrivate(new PKCS8EncodedKeySpec(Util.fromHexString(privateKey)));
115: </pre>

### Components to change

- Review and adapt these evidenced components: jenkins-master/test/src/test/java/hudson/model/UsageStatisticsTest.java:113 (KeyFactory, method Needs confirmation)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for jenkins-master/test/src/test/java/hudson/model/UsageStatisticsTest.java:113 (KeyFactory, method Needs confirmation). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.


## Replacement decisions

Application modified/encrypted: **No — assessment only**.

- F0001: **Modernize existing cryptography**. Purpose-appropriate modern hash or authenticated encryption. This is a classical security review, separate from PQ migration. Confirm how the primitive is used before choosing its replacement.
- F0002: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0003: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0004: **PQ replacement candidate**. Supported ML-KEM-based key establishment. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0005: **PQ replacement candidate**. Supported ML-KEM-based key establishment. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0006: **PQ replacement candidate**. Supported ML-KEM-based key establishment. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0007: **PQ replacement candidate**. Supported ML-KEM-based key establishment. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0008: **PQ replacement candidate**. Supported ML-KEM-based key establishment. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0009: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0010: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0011: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0012: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0013: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0014: **Modernize existing cryptography**. Purpose-appropriate modern hash or authenticated encryption. This is a classical security review, separate from PQ migration. Confirm how the primitive is used before choosing its replacement.
- F0015: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0016: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0017: **Modernize existing cryptography**. Purpose-appropriate modern hash or authenticated encryption. This is a classical security review, separate from PQ migration. Confirm how the primitive is used before choosing its replacement.
- F0018: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0019: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0020: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0021: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0022: **PQ replacement candidate**. Redesign: ML-KEM key establishment + authenticated data encryption. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0023: **Modernize existing cryptography**. Purpose-appropriate modern hash or authenticated encryption. This is a classical security review, separate from PQ migration. Confirm how the primitive is used before choosing its replacement.
- F0024: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0025: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0026: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0027: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0028: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0029: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0030: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0031: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0032: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0033: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0034: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0035: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0036: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0037: **PQ replacement candidate**. ML-DSA / SLH-DSA signatures. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0038: **Modernize existing cryptography**. Purpose-appropriate modern hash or authenticated encryption. This is a classical security review, separate from PQ migration. Confirm how the primitive is used before choosing its replacement.
- F0039: **PQ replacement candidate**. ML-DSA / SLH-DSA signatures. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0040: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0041: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0042: **PQ replacement candidate**. ML-DSA / SLH-DSA signatures. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0043: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
