# Application-specific migration roadmap

Work packages group same-file, same-family, same-purpose findings. Deployment and asset boundaries need confirmation. Lessons/examples/tests are separate from production candidates. QES and dates require verified inventory; use the existing CSV planner.

Only evidenced direct local key flow creates prerequisite edges. Cross-file calls, aliases, dynamic dispatch and external dependencies need confirmation.

## Provisional migration priority

No confirmed production PQ migration candidates

A source ZIP alone cannot confirm production deployment. Possible candidates are provisional; empty confirmed scope is not a safety verdict.

Source-only policy v1: keep scopes separate. Within each scope, known classical public-key operations with an identifiable purpose precede key-lifecycle investigation, while unresolved algorithms remain unranked pending confirmation. Within the same class, directly annotated endpoint methods precede calls without that clue. These are investigation/migration preparation priorities, not measured risk. Promote prerequisites to the earliest dependent tier and order them first. Equal evidence stays tied. Filenames and occurrence counts never break ties. No criticality, retention, internet exposure, effort, QES or dates are inferred.

### possible production candidates

- **Priority 1 — tied; relative priority needs confirmation — M001**: Key lifecycle: RSA. Locations: spring-security-main/core/src/main/java/org/springframework/security/converter/RsaKeyConverters.java:154
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 1 — tied; relative priority needs confirmation — M003**: Key lifecycle: RSA. Locations: spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/KeyStoreKeyFactory.java:91
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 1 — tied; relative priority needs confirmation — M004**: Key lifecycle: RSA. Locations: spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaKeyHelper.java:93; spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaKeyHelper.java:156; spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaKeyHelper.java:249
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority needs confirmation — M002**: Resolve algorithm: &lt;dynamic&gt;. Locations: spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/CipherUtils.java:59; spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/CipherUtils.java:75
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority needs confirmation — M005**: Resolve algorithm: &lt;dynamic&gt;. Locations: spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaRawEncryptor.java:122; spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaRawEncryptor.java:146
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority needs confirmation — M006**: Resolve algorithm: &lt;dynamic&gt;. Locations: spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaSecretEncryptor.java:184; spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaSecretEncryptor.java:221
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority needs confirmation — M007**: Resolve algorithm: &lt;dynamic&gt;. Locations: spring-security-main/crypto/src/main/java/org/springframework/security/crypto/password/Digester.java:66
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority needs confirmation — M008**: Resolve algorithm: &lt;dynamic&gt;. Locations: spring-security-main/crypto/src/main/java/org/springframework/security/crypto/password/Pbkdf2PasswordEncoder.java:174; spring-security-main/crypto/src/main/java/org/springframework/security/crypto/password/Pbkdf2PasswordEncoder.java:228
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority needs confirmation — M009**: Resolve algorithm: &lt;dynamic&gt;. Locations: spring-security-main/web/src/main/java/org/springframework/security/web/authentication/rememberme/TokenBasedRememberMeServices.java:186; spring-security-main/web/src/main/java/org/springframework/security/web/authentication/rememberme/TokenBasedRememberMeServices.java:202
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

### lessons/examples

No tasks in this scope.

### tests

- **Priority 1 — provisional — M027**: Signature: SHA256withECDSA. Locations: spring-security-main/webauthn/src/test/java/org/springframework/security/web/webauthn/management/Webauthn4jRelyingPartyOperationsTests.java:806
  Reason: Known classical public-key algorithm with an identifiable signature purpose.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Evaluate ML-DSA or SLH-DSA only where the signature protocol and all verifiers support it; no direct string substitution.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M010**: Key lifecycle: RSA. Locations: spring-security-main/config/src/test/java/org/springframework/security/config/annotation/web/configurers/oauth2/client/OidcLogoutConfigurerTests.java:603
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M011**: Key lifecycle: RSA. Locations: spring-security-main/config/src/test/java/org/springframework/security/config/annotation/web/configurers/oauth2/server/resource/OAuth2ResourceServerConfigurerTests.java:2346
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M012**: Key lifecycle: RSA. Locations: spring-security-main/config/src/test/java/org/springframework/security/config/web/server/OAuth2ResourceServerSpecTests.java:736
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M013**: Key lifecycle: RSA. Locations: spring-security-main/config/src/test/java/org/springframework/security/config/web/server/OidcLogoutSpecTests.java:724
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M015**: Key lifecycle: RSA. Locations: spring-security-main/oauth2/oauth2-authorization-server/src/test/java/org/springframework/security/oauth2/server/authorization/util/X509CertificateUtils.java:75
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M016**: Key lifecycle: RSA. Locations: spring-security-main/oauth2/oauth2-client/src/test/java/org/springframework/security/oauth2/client/endpoint/NimbusJwtClientAuthenticationParametersConverterTests.java:266
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M017**: Key lifecycle: RSA. Locations: spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jose/TestJwks.java:42
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M018**: Key lifecycle: EC. Locations: spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jose/TestKeys.java:137
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M019**: Key lifecycle: RSA. Locations: spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jose/TestKeys.java:47
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M020**: Key lifecycle: RSA. Locations: spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jose/X509CertificateUtils.java:76
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M021**: Key lifecycle: RSA. Locations: spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jwt/NimbusJwtDecoderTests.java:141
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M022**: Key lifecycle: EC. Locations: spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jwt/NimbusJwtEncoderDecoderTests.java:90
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M023**: Key lifecycle: RSA. Locations: spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jwt/NimbusJwtEncoderDecoderTests.java:72
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M024**: Key lifecycle: RSA. Locations: spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jwt/NimbusReactiveJwtDecoderTests.java:127; spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jwt/NimbusReactiveJwtDecoderTests.java:163
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M026**: Key lifecycle: EC. Locations: spring-security-main/webauthn/src/test/java/org/springframework/security/web/webauthn/management/Webauthn4jRelyingPartyOperationsTests.java:728
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority needs confirmation — M014**: Resolve algorithm: &lt;dynamic&gt;. Locations: spring-security-main/crypto/src/test/java/org/springframework/security/crypto/encrypt/CryptoAssumptions.java:43
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority needs confirmation — M025**: Resolve algorithm: &lt;dynamic&gt;. Locations: spring-security-main/web/src/test/java/org/springframework/security/test/web/CodecTestUtils.java:60
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

Configuration clues are archive-level context only. No link to a particular task or effective deployment is established, so they do not increase priority.

## M001: Key lifecycle: RSA

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- spring-security-main/core/src/main/java/org/springframework/security/converter/RsaKeyConverters.java:154 — RSA / KeyFactory; method: rsaFactory
<pre>153: 		try {
154: 			return KeyFactory.getInstance(&quot;RSA&quot;);
155: 		}
156: 		catch (NoSuchAlgorithmException ex) {</pre>

### Components to change

- Review and adapt these evidenced components: spring-security-main/core/src/main/java/org/springframework/security/converter/RsaKeyConverters.java:154 (KeyFactory, method rsaFactory)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for spring-security-main/core/src/main/java/org/springframework/security/converter/RsaKeyConverters.java:154 (KeyFactory, method rsaFactory). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M002: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: SecretKeyFactory is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/CipherUtils.java:59 — &lt;dynamic&gt; / SecretKeyFactory; method: Needs confirmation
<pre>58: 		try {
59: 			SecretKeyFactory factory = SecretKeyFactory.getInstance(algorithm);
60: 			return factory.generateSecret(keySpec);
61: 		}</pre>
- spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/CipherUtils.java:75 — &lt;dynamic&gt; / Cipher; method: Needs confirmation
<pre>74: 		try {
75: 			return Cipher.getInstance(algorithm);
76: 		}
77: 		catch (NoSuchAlgorithmException ex) {</pre>

### Components to change

- Review and adapt these evidenced components: spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/CipherUtils.java:59 (SecretKeyFactory, method Needs confirmation); spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/CipherUtils.java:75 (Cipher, method Needs confirmation)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/CipherUtils.java:59 (SecretKeyFactory, method Needs confirmation); spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/CipherUtils.java:75 (Cipher, method Needs confirmation). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M003: Key lifecycle: RSA

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/KeyStoreKeyFactory.java:91 — RSA / KeyFactory; method: getKeyPair
<pre>90: 				RSAPublicKeySpec spec = new RSAPublicKeySpec(key.getModulus(), key.getPublicExponent());
91: 				publicKey = KeyFactory.getInstance(&quot;RSA&quot;).generatePublic(spec);
92: 			}
93: 			return new KeyPair(publicKey, key);</pre>

### Components to change

- Review and adapt these evidenced components: spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/KeyStoreKeyFactory.java:91 (KeyFactory, method getKeyPair)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/KeyStoreKeyFactory.java:91 (KeyFactory, method getKeyPair). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M004: Key lifecycle: RSA

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaKeyHelper.java:93 — RSA / KeyFactory; method: Needs confirmation
<pre>92: 		try {
93: 			KeyFactory fact = KeyFactory.getInstance(&quot;RSA&quot;);
94: 			switch (type) {
95: 				case &quot;[redacted]&quot; -&gt; {</pre>
- spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaKeyHelper.java:156 — RSA / KeyPairGenerator; method: Needs confirmation
<pre>155: 		try {
156: 			final KeyPairGenerator keyGen = KeyPairGenerator.getInstance(&quot;RSA&quot;);
157: 			keyGen.initialize(1024);
158: 			return keyGen.generateKeyPair();</pre>
- spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaKeyHelper.java:249 — RSA / KeyFactory; method: Needs confirmation
<pre>248: 		try {
249: 			return (RSAPublicKey) KeyFactory.getInstance(&quot;RSA&quot;).generatePublic(new RSAPublicKeySpec(n, e));
250: 		}
251: 		catch (Exception ex) {</pre>

### Components to change

- Review and adapt these evidenced components: spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaKeyHelper.java:93 (KeyFactory, method Needs confirmation); spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaKeyHelper.java:156 (KeyPairGenerator, method Needs confirmation); spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaKeyHelper.java:249 (KeyFactory, method Needs confirmation)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaKeyHelper.java:93 (KeyFactory, method Needs confirmation); spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaKeyHelper.java:156 (KeyPairGenerator, method Needs confirmation); spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaKeyHelper.java:249 (KeyFactory, method Needs confirmation). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M005: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: Cipher is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaRawEncryptor.java:122 — &lt;dynamic&gt; / Cipher; method: encrypt
<pre>121: 		try {
122: 			final Cipher cipher = Cipher.getInstance(alg.getJceName());
123: 			int limit = Math.min(text.length, alg.getMaxLength());
124: 			int pos = 0;</pre>
- spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaRawEncryptor.java:146 — &lt;dynamic&gt; / Cipher; method: decrypt
<pre>145: 		try {
146: 			final Cipher cipher = Cipher.getInstance(alg.getJceName());
147: 			int maxLength = getByteLength(key);
148: 			int pos = 0;</pre>

### Components to change

- Review and adapt these evidenced components: spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaRawEncryptor.java:122 (Cipher, method encrypt); spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaRawEncryptor.java:146 (Cipher, method decrypt)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaRawEncryptor.java:122 (Cipher, method encrypt); spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaRawEncryptor.java:146 (Cipher, method decrypt). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M006: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: Cipher is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaSecretEncryptor.java:184 — &lt;dynamic&gt; / Cipher; method: encrypt
<pre>183: 		try {
184: 			final Cipher cipher = Cipher.getInstance(alg.getJceName());
185: 			cipher.init(Cipher.ENCRYPT_MODE, key);
186: 			byte[] secret = cipher.doFinal(random);</pre>
- spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaSecretEncryptor.java:221 — &lt;dynamic&gt; / Cipher; method: decrypt
<pre>220: 			input.read(random);
221: 			final Cipher cipher = Cipher.getInstance(alg.getJceName());
222: 			cipher.init(Cipher.DECRYPT_MODE, key);
223: 			String secret = new String(Hex.encode(cipher.doFinal(random)));</pre>

### Components to change

- Review and adapt these evidenced components: spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaSecretEncryptor.java:184 (Cipher, method encrypt); spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaSecretEncryptor.java:221 (Cipher, method decrypt)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaSecretEncryptor.java:184 (Cipher, method encrypt); spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaSecretEncryptor.java:221 (Cipher, method decrypt). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M007: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: MessageDigest is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- spring-security-main/crypto/src/main/java/org/springframework/security/crypto/password/Digester.java:66 — &lt;dynamic&gt; / MessageDigest; method: createDigest
<pre>65: 		try {
66: 			return MessageDigest.getInstance(algorithm);
67: 		}
68: 		catch (NoSuchAlgorithmException ex) {</pre>

### Components to change

- Review and adapt these evidenced components: spring-security-main/crypto/src/main/java/org/springframework/security/crypto/password/Digester.java:66 (MessageDigest, method createDigest)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for spring-security-main/crypto/src/main/java/org/springframework/security/crypto/password/Digester.java:66 (MessageDigest, method createDigest). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M008: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: SecretKeyFactory is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- spring-security-main/crypto/src/main/java/org/springframework/security/crypto/password/Pbkdf2PasswordEncoder.java:174 — &lt;dynamic&gt; / SecretKeyFactory; method: setAlgorithm
<pre>173: 		try {
174: 			SecretKeyFactory.getInstance(algorithmName);
175: 			this.algorithm = algorithmName;
176: 		}</pre>
- spring-security-main/crypto/src/main/java/org/springframework/security/crypto/password/Pbkdf2PasswordEncoder.java:228 — &lt;dynamic&gt; / SecretKeyFactory; method: encodedNonNullPassword
<pre>227: 					EncodingUtils.concatenate(salt, this.secret), this.iterations, this.hashWidth);
228: 			SecretKeyFactory skf = SecretKeyFactory.getInstance(this.algorithm);
229: 			return EncodingUtils.concatenate(salt, skf.generateSecret(spec).getEncoded());
230: 		}</pre>

### Components to change

- Review and adapt these evidenced components: spring-security-main/crypto/src/main/java/org/springframework/security/crypto/password/Pbkdf2PasswordEncoder.java:174 (SecretKeyFactory, method setAlgorithm); spring-security-main/crypto/src/main/java/org/springframework/security/crypto/password/Pbkdf2PasswordEncoder.java:228 (SecretKeyFactory, method encodedNonNullPassword)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for spring-security-main/crypto/src/main/java/org/springframework/security/crypto/password/Pbkdf2PasswordEncoder.java:174 (SecretKeyFactory, method setAlgorithm); spring-security-main/crypto/src/main/java/org/springframework/security/crypto/password/Pbkdf2PasswordEncoder.java:228 (SecretKeyFactory, method encodedNonNullPassword). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M009: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: MessageDigest is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- spring-security-main/web/src/main/java/org/springframework/security/web/authentication/rememberme/TokenBasedRememberMeServices.java:186 — &lt;dynamic&gt; / MessageDigest; method: makeTokenSignature
<pre>185: 		try {
186: 			MessageDigest digest = MessageDigest.getInstance(this.encodingAlgorithm.getDigestAlgorithm());
187: 			return new String(Hex.encode(digest.digest(data.getBytes())));
188: 		}</pre>
- spring-security-main/web/src/main/java/org/springframework/security/web/authentication/rememberme/TokenBasedRememberMeServices.java:202 — &lt;dynamic&gt; / MessageDigest; method: makeTokenSignature
<pre>201: 		try {
202: 			MessageDigest digest = MessageDigest.getInstance(algorithm.getDigestAlgorithm());
203: 			return new String(Hex.encode(digest.digest(data.getBytes())));
204: 		}</pre>

### Components to change

- Review and adapt these evidenced components: spring-security-main/web/src/main/java/org/springframework/security/web/authentication/rememberme/TokenBasedRememberMeServices.java:186 (MessageDigest, method makeTokenSignature); spring-security-main/web/src/main/java/org/springframework/security/web/authentication/rememberme/TokenBasedRememberMeServices.java:202 (MessageDigest, method makeTokenSignature)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for spring-security-main/web/src/main/java/org/springframework/security/web/authentication/rememberme/TokenBasedRememberMeServices.java:186 (MessageDigest, method makeTokenSignature); spring-security-main/web/src/main/java/org/springframework/security/web/authentication/rememberme/TokenBasedRememberMeServices.java:202 (MessageDigest, method makeTokenSignature). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M010: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- spring-security-main/config/src/test/java/org/springframework/security/config/annotation/web/configurers/oauth2/client/OidcLogoutConfigurerTests.java:603 — RSA / KeyPairGenerator; method: key
<pre>602: 			try {
603: 				KeyPair pair = KeyPairGenerator.getInstance(&quot;RSA&quot;).generateKeyPair();
604: 				return new RSAKey.Builder((RSAPublicKey) pair.getPublic()).privateKey(pair.getPrivate()).build();
605: 			}</pre>

### Components to change

- Review and adapt these evidenced components: spring-security-main/config/src/test/java/org/springframework/security/config/annotation/web/configurers/oauth2/client/OidcLogoutConfigurerTests.java:603 (KeyPairGenerator, method key)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for spring-security-main/config/src/test/java/org/springframework/security/config/annotation/web/configurers/oauth2/client/OidcLogoutConfigurerTests.java:603 (KeyPairGenerator, method key). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M011: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- spring-security-main/config/src/test/java/org/springframework/security/config/annotation/web/configurers/oauth2/server/resource/OAuth2ResourceServerConfigurerTests.java:2346 — RSA / KeyFactory; method: Needs confirmation
<pre>2345: 		JwtDecoder decoder() throws Exception {
2346: 			RSAPublicKey publicKey = (RSAPublicKey) KeyFactory.getInstance(&quot;RSA&quot;)
2347: 				.generatePublic(new X509EncodedKeySpec(this.spec));
2348: 			return NimbusJwtDecoder.withPublicKey(publicKey).build();</pre>

### Components to change

- Review and adapt these evidenced components: spring-security-main/config/src/test/java/org/springframework/security/config/annotation/web/configurers/oauth2/server/resource/OAuth2ResourceServerConfigurerTests.java:2346 (KeyFactory, method Needs confirmation)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for spring-security-main/config/src/test/java/org/springframework/security/config/annotation/web/configurers/oauth2/server/resource/OAuth2ResourceServerConfigurerTests.java:2346 (KeyFactory, method Needs confirmation). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M012: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- spring-security-main/config/src/test/java/org/springframework/security/config/web/server/OAuth2ResourceServerSpecTests.java:736 — RSA / KeyFactory; method: publicKey
<pre>735: 		try {
736: 			KeyFactory factory = KeyFactory.getInstance(&quot;RSA&quot;);
737: 			rsaPublicKey = (RSAPublicKey) factory.generatePublic(spec);
738: 		}</pre>

### Components to change

- Review and adapt these evidenced components: spring-security-main/config/src/test/java/org/springframework/security/config/web/server/OAuth2ResourceServerSpecTests.java:736 (KeyFactory, method publicKey)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for spring-security-main/config/src/test/java/org/springframework/security/config/web/server/OAuth2ResourceServerSpecTests.java:736 (KeyFactory, method publicKey). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M013: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- spring-security-main/config/src/test/java/org/springframework/security/config/web/server/OidcLogoutSpecTests.java:724 — RSA / KeyPairGenerator; method: key
<pre>723: 			try {
724: 				KeyPair pair = KeyPairGenerator.getInstance(&quot;RSA&quot;).generateKeyPair();
725: 				return new RSAKey.Builder((RSAPublicKey) pair.getPublic()).privateKey(pair.getPrivate()).build();
726: 			}</pre>

### Components to change

- Review and adapt these evidenced components: spring-security-main/config/src/test/java/org/springframework/security/config/web/server/OidcLogoutSpecTests.java:724 (KeyPairGenerator, method key)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for spring-security-main/config/src/test/java/org/springframework/security/config/web/server/OidcLogoutSpecTests.java:724 (KeyPairGenerator, method key). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M014: Resolve algorithm: &lt;dynamic&gt;

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: Cipher is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- spring-security-main/crypto/src/test/java/org/springframework/security/crypto/encrypt/CryptoAssumptions.java:43 — &lt;dynamic&gt; / Cipher; method: assumeAes256
<pre>42: 		try {
43: 			Cipher.getInstance(cipherAlgorithm);
44: 			aes256Available = Cipher.getMaxAllowedKeyLength(&quot;[redacted]&quot;) &gt;= 256;
45: 		}</pre>

### Components to change

- Review and adapt these evidenced components: spring-security-main/crypto/src/test/java/org/springframework/security/crypto/encrypt/CryptoAssumptions.java:43 (Cipher, method assumeAes256)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for spring-security-main/crypto/src/test/java/org/springframework/security/crypto/encrypt/CryptoAssumptions.java:43 (Cipher, method assumeAes256). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M015: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- spring-security-main/oauth2/oauth2-authorization-server/src/test/java/org/springframework/security/oauth2/server/authorization/util/X509CertificateUtils.java:75 — RSA / KeyPairGenerator; method: generateRSAKeyPair
<pre>74: 		try {
75: 			KeyPairGenerator keyPairGenerator = KeyPairGenerator.getInstance(&quot;RSA&quot;, BC_PROVIDER);
76: 			keyPairGenerator.initialize(new RSAKeyGenParameterSpec(2048, RSAKeyGenParameterSpec.F4));
77: 			keyPair = keyPairGenerator.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: spring-security-main/oauth2/oauth2-authorization-server/src/test/java/org/springframework/security/oauth2/server/authorization/util/X509CertificateUtils.java:75 (KeyPairGenerator, method generateRSAKeyPair)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for spring-security-main/oauth2/oauth2-authorization-server/src/test/java/org/springframework/security/oauth2/server/authorization/util/X509CertificateUtils.java:75 (KeyPairGenerator, method generateRSAKeyPair). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M016: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- spring-security-main/oauth2/oauth2-client/src/test/java/org/springframework/security/oauth2/client/endpoint/NimbusJwtClientAuthenticationParametersConverterTests.java:266 — RSA / KeyPairGenerator; method: generateRsaJwk
<pre>265: 		try {
266: 			KeyPairGenerator keyPairGenerator = KeyPairGenerator.getInstance(&quot;RSA&quot;);
267: 			keyPairGenerator.initialize(2048);
268: 			keyPair = keyPairGenerator.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: spring-security-main/oauth2/oauth2-client/src/test/java/org/springframework/security/oauth2/client/endpoint/NimbusJwtClientAuthenticationParametersConverterTests.java:266 (KeyPairGenerator, method generateRsaJwk)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for spring-security-main/oauth2/oauth2-client/src/test/java/org/springframework/security/oauth2/client/endpoint/NimbusJwtClientAuthenticationParametersConverterTests.java:266 (KeyPairGenerator, method generateRsaJwk). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M017: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jose/TestJwks.java:42 — RSA / KeyPairGenerator; method: Needs confirmation
<pre>41: 		try {
42: 			rsaKeyPairGenerator = KeyPairGenerator.getInstance(&quot;RSA&quot;);
43: 			rsaKeyPairGenerator.initialize(2048);
44: 		}</pre>

### Components to change

- Review and adapt these evidenced components: spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jose/TestJwks.java:42 (KeyPairGenerator, method Needs confirmation)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jose/TestJwks.java:42 (KeyPairGenerator, method Needs confirmation). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M018: Key lifecycle: EC

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jose/TestKeys.java:137 — EC / KeyPairGenerator; method: Needs confirmation
<pre>136: 		try {
137: 			KeyPairGenerator keyPairGenerator = KeyPairGenerator.getInstance(&quot;EC&quot;);
138: 			keyPairGenerator.initialize(ecParameterSpec);
139: 			keyPair = keyPairGenerator.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jose/TestKeys.java:137 (KeyPairGenerator, method Needs confirmation)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jose/TestKeys.java:137 (KeyPairGenerator, method Needs confirmation). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M019: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jose/TestKeys.java:47 — RSA / KeyFactory; method: Needs confirmation
<pre>46: 		try {
47: 			kf = KeyFactory.getInstance(&quot;RSA&quot;);
48: 		}
49: 		catch (NoSuchAlgorithmException ex) {</pre>

### Components to change

- Review and adapt these evidenced components: spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jose/TestKeys.java:47 (KeyFactory, method Needs confirmation)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jose/TestKeys.java:47 (KeyFactory, method Needs confirmation). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M020: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jose/X509CertificateUtils.java:76 — RSA / KeyPairGenerator; method: Needs confirmation
<pre>75: 		try {
76: 			KeyPairGenerator keyPairGenerator = KeyPairGenerator.getInstance(&quot;RSA&quot;, BC_PROVIDER);
77: 			keyPairGenerator.initialize(new RSAKeyGenParameterSpec(2048, RSAKeyGenParameterSpec.F4));
78: 			keyPair = keyPairGenerator.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jose/X509CertificateUtils.java:76 (KeyPairGenerator, method Needs confirmation)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jose/X509CertificateUtils.java:76 (KeyPairGenerator, method Needs confirmation). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M021: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jwt/NimbusJwtDecoderTests.java:141 — RSA / KeyFactory; method: keyFactory
<pre>140: 	public static void keyFactory() throws NoSuchAlgorithmException {
141: 		kf = KeyFactory.getInstance(&quot;RSA&quot;);
142: 	}
143: </pre>

### Components to change

- Review and adapt these evidenced components: spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jwt/NimbusJwtDecoderTests.java:141 (KeyFactory, method keyFactory)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jwt/NimbusJwtDecoderTests.java:141 (KeyFactory, method keyFactory). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M022: Key lifecycle: EC

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jwt/NimbusJwtEncoderDecoderTests.java:90 — EC / KeyPairGenerator; method: Needs confirmation
<pre>89: 	void encodeAndDecodeES256() throws GeneralSecurityException, JOSEException {
90: 		KeyPairGenerator keyPairGenerator = KeyPairGenerator.getInstance(&quot;EC&quot;);
91: 		keyPairGenerator.initialize(new ECGenParameterSpec(&quot;[redacted]&quot;));
92: 		KeyPair keyPair = keyPairGenerator.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jwt/NimbusJwtEncoderDecoderTests.java:90 (KeyPairGenerator, method Needs confirmation)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jwt/NimbusJwtEncoderDecoderTests.java:90 (KeyPairGenerator, method Needs confirmation). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M023: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jwt/NimbusJwtEncoderDecoderTests.java:72 — RSA / KeyPairGenerator; method: Needs confirmation
<pre>71: 	void encodeAndDecodeRS256() throws GeneralSecurityException {
72: 		KeyPairGenerator keyPairGenerator = KeyPairGenerator.getInstance(&quot;RSA&quot;);
73: 		keyPairGenerator.initialize(2048);
74: 		KeyPair keyPair = keyPairGenerator.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jwt/NimbusJwtEncoderDecoderTests.java:72 (KeyPairGenerator, method Needs confirmation)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jwt/NimbusJwtEncoderDecoderTests.java:72 (KeyPairGenerator, method Needs confirmation). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M024: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jwt/NimbusReactiveJwtDecoderTests.java:127 — RSA / KeyFactory; method: keyFactory
<pre>126: 	public static void keyFactory() throws NoSuchAlgorithmException {
127: 		kf = KeyFactory.getInstance(&quot;RSA&quot;);
128: 	}
129: </pre>
- spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jwt/NimbusReactiveJwtDecoderTests.java:163 — RSA / KeyFactory; method: decodeWhenRSAPublicKeyThenSuccess
<pre>162: 			.decode(&quot;[redacted]&quot;);
163: 		RSAPublicKey publicKey = (RSAPublicKey) KeyFactory.getInstance(&quot;RSA&quot;)
164: 			.generatePublic(new X509EncodedKeySpec(bytes));
165: 		this.decoder = new NimbusReactiveJwtDecoder(publicKey);</pre>

### Components to change

- Review and adapt these evidenced components: spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jwt/NimbusReactiveJwtDecoderTests.java:127 (KeyFactory, method keyFactory); spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jwt/NimbusReactiveJwtDecoderTests.java:163 (KeyFactory, method decodeWhenRSAPublicKeyThenSuccess)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jwt/NimbusReactiveJwtDecoderTests.java:127 (KeyFactory, method keyFactory); spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jwt/NimbusReactiveJwtDecoderTests.java:163 (KeyFactory, method decodeWhenRSAPublicKeyThenSuccess). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M025: Resolve algorithm: &lt;dynamic&gt;

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: MessageDigest is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- spring-security-main/web/src/test/java/org/springframework/security/test/web/CodecTestUtils.java:60 — &lt;dynamic&gt; / MessageDigest; method: algorithmHex
<pre>59: 		try {
60: 			MessageDigest digest = MessageDigest.getInstance(algorithmName);
61: 			return new String(Hex.encode(digest.digest(data.getBytes())));
62: 		}</pre>

### Components to change

- Review and adapt these evidenced components: spring-security-main/web/src/test/java/org/springframework/security/test/web/CodecTestUtils.java:60 (MessageDigest, method algorithmHex)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for spring-security-main/web/src/test/java/org/springframework/security/test/web/CodecTestUtils.java:60 (MessageDigest, method algorithmHex). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M026: Key lifecycle: EC

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- spring-security-main/webauthn/src/test/java/org/springframework/security/web/webauthn/management/Webauthn4jRelyingPartyOperationsTests.java:728 — EC / KeyPairGenerator; method: generateEcKeyPair
<pre>727: 	private static KeyPair generateEcKeyPair() throws Exception {
728: 		KeyPairGenerator keyPairGenerator = KeyPairGenerator.getInstance(&quot;EC&quot;);
729: 		keyPairGenerator.initialize(new ECGenParameterSpec(&quot;[redacted]&quot;));
730: 		return keyPairGenerator.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: spring-security-main/webauthn/src/test/java/org/springframework/security/web/webauthn/management/Webauthn4jRelyingPartyOperationsTests.java:728 (KeyPairGenerator, method generateEcKeyPair)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for spring-security-main/webauthn/src/test/java/org/springframework/security/web/webauthn/management/Webauthn4jRelyingPartyOperationsTests.java:728 (KeyPairGenerator, method generateEcKeyPair). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M027: Signature: SHA256withECDSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: high for API purpose; runtime use unverified. Evidence: Signature.getInstance is a signing/verification API.
Replacement: Evaluate ML-DSA or SLH-DSA only where the signature protocol and all verifiers support it; no direct string substitution.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- spring-security-main/webauthn/src/test/java/org/springframework/security/web/webauthn/management/Webauthn4jRelyingPartyOperationsTests.java:806 — SHA256withECDSA / Signature; method: assertionWithSignCount
<pre>805: 
806: 		Signature ecdsa = Signature.getInstance(&quot;SHA256withECDSA&quot;);
807: 		ecdsa.initSign(keyPair.getPrivate());
808: 		ecdsa.update(authenticatorDataBytes);</pre>

### Components to change

- Review and adapt these evidenced components: spring-security-main/webauthn/src/test/java/org/springframework/security/web/webauthn/management/Webauthn4jRelyingPartyOperationsTests.java:806 (Signature, method assertionWithSignCount)
- Update the evidenced signature creation/verification calls and their key-loading interfaces.
- Version signature encodings and coordinate signing and verifying consumers.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for spring-security-main/webauthn/src/test/java/org/springframework/security/web/webauthn/management/Webauthn4jRelyingPartyOperationsTests.java:806 (Signature, method assertionWithSignCount). Establish current behavior before changing these calls.
- Sign and verify representative payloads with the proposed provider; reject modified payloads, signatures and wrong keys.
- Test existing signature verification during transition, unsupported algorithm rejection, key rotation, payload sizes and latency.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

