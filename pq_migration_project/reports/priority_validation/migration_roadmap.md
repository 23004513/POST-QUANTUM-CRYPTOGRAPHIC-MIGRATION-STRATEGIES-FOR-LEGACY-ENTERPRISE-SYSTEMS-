# Application-specific migration roadmap

Work packages group same-file, same-family, same-purpose findings. Deployment and asset boundaries need confirmation. Lessons/examples/tests are separate from production candidates. QES and dates require verified inventory; use the existing CSV planner.

Only evidenced direct local key flow creates prerequisite edges. Cross-file calls, aliases, dynamic dispatch and external dependencies need confirmation.

## Provisional migration priority

No confirmed production PQ migration candidates

A source ZIP alone cannot confirm production deployment. Possible candidates are provisional; empty confirmed scope is not a safety verdict.

Source-only policy v1: keep scopes separate. Within each scope, known classical public-key operations with an identifiable purpose precede key-lifecycle investigation, then unresolved algorithms. Within the same class, directly annotated endpoint methods precede calls without that clue. These are investigation/migration preparation priorities, not measured risk. Promote prerequisites to the earliest dependent tier and order them first. Equal evidence stays tied. Filenames and occurrence counts never break ties. No criticality, retention, internet exposure, effort, QES or dates are inferred.

### possible production candidates

No tasks in this scope.

### lessons/examples

- **Priority 1 — tied; relative priority needs confirmation — M002**: Signature: SHA256withRSA. Locations: WebGoat-main/src/main/java/org/owasp/webgoat/lessons/cryptography/CryptoUtil.java:67; WebGoat-main/src/main/java/org/owasp/webgoat/lessons/cryptography/CryptoUtil.java:96
  Reason: Known classical public-key algorithm with an identifiable signature purpose.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Evaluate ML-DSA or SLH-DSA only where the signature protocol and all verifiers support it; no direct string substitution.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

- **Priority 1 — tied; relative priority needs confirmation — M005**: Signature: SHA256withECDSA. Locations: WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/VirtualAuthenticator.java:165
  Reason: Known classical public-key algorithm with an identifiable signature purpose.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Evaluate ML-DSA or SLH-DSA only where the signature protocol and all verifiers support it; no direct string substitution.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

- **Priority 2 — tied; relative priority needs confirmation — M001**: Key lifecycle: RSA. Locations: WebGoat-main/src/main/java/org/owasp/webgoat/lessons/cryptography/CryptoUtil.java:39; WebGoat-main/src/main/java/org/owasp/webgoat/lessons/cryptography/CryptoUtil.java:144
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

- **Priority 2 — tied; relative priority needs confirmation — M004**: Key lifecycle: EC. Locations: WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/VirtualAuthenticator.java:48
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

- **Priority 2 — tied; relative priority needs confirmation — M007**: Key lifecycle: EC. Locations: WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/WebAuthnSupport.java:290
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

- **Priority 2 — tied; relative priority needs confirmation — M008**: Key lifecycle: Ed25519. Locations: WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/WebAuthnSupport.java:298
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

- **Priority 2 — tied; relative priority needs confirmation — M009**: Key lifecycle: RSA. Locations: WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/WebAuthnSupport.java:303
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

- **Priority 3 — tied; relative priority needs confirmation — M003**: Resolve algorithm: &lt;dynamic&gt;. Locations: WebGoat-main/src/main/java/org/owasp/webgoat/lessons/cryptography/HashingAssignment.java:84
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

- **Priority 3 — tied; relative priority needs confirmation — M006**: Resolve algorithm: &lt;dynamic&gt;. Locations: WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/WebAuthnSupport.java:316
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

### tests

- **Priority 1 — tied; relative priority needs confirmation — M010**: Key lifecycle: RSA. Locations: WebGoat-main/src/it/java/org/owasp/webgoat/integration/JWTLessonIntegrationTest.java:252
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

- **Priority 1 — tied; relative priority needs confirmation — M011**: Key lifecycle: RSA. Locations: WebGoat-main/src/test/java/org/owasp/webgoat/lessons/jwt/claimmisuse/JWTHeaderJKUEndpointTest.java:51
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

Configuration clues are archive-level context only. No link to a particular task or effective deployment is established, so they do not increase priority.
WebGoat-main/src/main/resources/application-webgoat.properties:16 — TLS disabled/default false

This archive identifies itself as training software. Preserve teaching objectives; findings do not establish production vulnerabilities.

## M001: Key lifecycle: RSA

Scope: lesson/example. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- WebGoat-main/src/main/java/org/owasp/webgoat/lessons/cryptography/CryptoUtil.java:39 — RSA / KeyPairGenerator; method: generateKeyPair
<pre>38:       throws NoSuchAlgorithmException, InvalidAlgorithmParameterException {
39:     KeyPairGenerator keyPairGenerator = KeyPairGenerator.getInstance(&quot;RSA&quot;);
40:     RSAKeyGenParameterSpec kpgSpec =
41:         new RSAKeyGenParameterSpec(</pre>
- WebGoat-main/src/main/java/org/owasp/webgoat/lessons/cryptography/CryptoUtil.java:144 — RSA / KeyFactory; method: getPrivateKeyFromPEM
<pre>143:     PKCS8EncodedKeySpec spec = new PKCS8EncodedKeySpec(decoded);
144:     KeyFactory kf = KeyFactory.getInstance(&quot;RSA&quot;);
145:     return kf.generatePrivate(spec);
146:   }</pre>

### Components to change

- Review and adapt these evidenced components: WebGoat-main/src/main/java/org/owasp/webgoat/lessons/cryptography/CryptoUtil.java:39 (KeyPairGenerator, method generateKeyPair); WebGoat-main/src/main/java/org/owasp/webgoat/lessons/cryptography/CryptoUtil.java:144 (KeyFactory, method getPrivateKeyFromPEM)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Preserve the lesson’s intended behavior; add a separate migrated example only if appropriate.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for WebGoat-main/src/main/java/org/owasp/webgoat/lessons/cryptography/CryptoUtil.java:39 (KeyPairGenerator, method generateKeyPair); WebGoat-main/src/main/java/org/owasp/webgoat/lessons/cryptography/CryptoUtil.java:144 (KeyFactory, method getPrivateKeyFromPEM). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M002: Signature: SHA256withRSA

Scope: lesson/example. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: high for API purpose; runtime use unverified. Evidence: Signature.getInstance is a signing/verification API.
Replacement: Evaluate ML-DSA or SLH-DSA only where the signature protocol and all verifiers support it; no direct string substitution.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- WebGoat-main/src/main/java/org/owasp/webgoat/lessons/cryptography/CryptoUtil.java:67 — SHA256withRSA / Signature; method: signMessage
<pre>66:                                         
67:       Signature instance = Signature.getInstance(&quot;SHA256withRSA&quot;);
68:       instance.initSign(privateKey);
69:       instance.update(message.getBytes(&quot;[redacted]&quot;));</pre>
- WebGoat-main/src/main/java/org/owasp/webgoat/lessons/cryptography/CryptoUtil.java:96 — SHA256withRSA / Signature; method: verifyMessage
<pre>95:                                         
96:       Signature instance = Signature.getInstance(&quot;SHA256withRSA&quot;);
97:       instance.initVerify(publicKey);
98:       instance.update(message.getBytes(&quot;[redacted]&quot;));</pre>

### Components to change

- Review and adapt these evidenced components: WebGoat-main/src/main/java/org/owasp/webgoat/lessons/cryptography/CryptoUtil.java:67 (Signature, method signMessage); WebGoat-main/src/main/java/org/owasp/webgoat/lessons/cryptography/CryptoUtil.java:96 (Signature, method verifyMessage)
- Update the evidenced signature creation/verification calls and their key-loading interfaces.
- Version signature encodings and coordinate signing and verifying consumers.

### Compatibility checks

- Preserve the lesson’s intended behavior; add a separate migrated example only if appropriate.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for WebGoat-main/src/main/java/org/owasp/webgoat/lessons/cryptography/CryptoUtil.java:67 (Signature, method signMessage); WebGoat-main/src/main/java/org/owasp/webgoat/lessons/cryptography/CryptoUtil.java:96 (Signature, method verifyMessage). Establish current behavior before changing these calls.
- Sign and verify representative payloads with the proposed provider; reject modified payloads, signatures and wrong keys.
- Test existing signature verification during transition, unsupported algorithm rejection, key rotation, payload sizes and latency.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M003: Resolve algorithm: &lt;dynamic&gt;

Scope: lesson/example. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: MessageDigest is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- WebGoat-main/src/main/java/org/owasp/webgoat/lessons/cryptography/HashingAssignment.java:84 — &lt;dynamic&gt; / MessageDigest; method: getHash
<pre>83:   public static String getHash(String secret, String algorithm) throws NoSuchAlgorithmException {
84:     MessageDigest md = MessageDigest.getInstance(algorithm);
85:     md.update(secret.getBytes());
86:     byte[] digest = md.digest();</pre>

### Components to change

- Review and adapt these evidenced components: WebGoat-main/src/main/java/org/owasp/webgoat/lessons/cryptography/HashingAssignment.java:84 (MessageDigest, method getHash)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Preserve the lesson’s intended behavior; add a separate migrated example only if appropriate.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for WebGoat-main/src/main/java/org/owasp/webgoat/lessons/cryptography/HashingAssignment.java:84 (MessageDigest, method getHash). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M004: Key lifecycle: EC

Scope: lesson/example. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/VirtualAuthenticator.java:48 — EC / KeyPairGenerator; method: createKey
<pre>47:     try {
48:       KeyPairGenerator generator = KeyPairGenerator.getInstance(&quot;EC&quot;);
49:       generator.initialize(new ECGenParameterSpec(&quot;[redacted]&quot;));
50:       String credentialId = base64Url(WebAuthnSupport.randomBytes(32));</pre>

### Components to change

- Review and adapt these evidenced components: WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/VirtualAuthenticator.java:48 (KeyPairGenerator, method createKey)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Preserve the lesson’s intended behavior; add a separate migrated example only if appropriate.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/VirtualAuthenticator.java:48 (KeyPairGenerator, method createKey). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M005: Signature: SHA256withECDSA

Scope: lesson/example. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: high for API purpose; runtime use unverified. Evidence: Signature.getInstance is a signing/verification API.
Replacement: Evaluate ML-DSA or SLH-DSA only where the signature protocol and all verifiers support it; no direct string substitution.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/VirtualAuthenticator.java:165 — SHA256withECDSA / Signature; method: sign
<pre>164:     try {
165:       Signature signature = Signature.getInstance(&quot;SHA256withECDSA&quot;);
166:       signature.initSign(keyPair.getPrivate());
167:       signature.update(data);</pre>

### Components to change

- Review and adapt these evidenced components: WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/VirtualAuthenticator.java:165 (Signature, method sign)
- Update the evidenced signature creation/verification calls and their key-loading interfaces.
- Version signature encodings and coordinate signing and verifying consumers.

### Compatibility checks

- Preserve the lesson’s intended behavior; add a separate migrated example only if appropriate.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/VirtualAuthenticator.java:165 (Signature, method sign). Establish current behavior before changing these calls.
- Sign and verify representative payloads with the proposed provider; reject modified payloads, signatures and wrong keys.
- Test existing signature verification during transition, unsupported algorithm rejection, key rotation, payload sizes and latency.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M006: Resolve algorithm: &lt;dynamic&gt;

Scope: lesson/example. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: Signature is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/WebAuthnSupport.java:316 — &lt;dynamic&gt; / Signature; method: verifySignature
<pre>315:     try {
316:       Signature verifier = Signature.getInstance(javaAlgorithmName(alg));
317:       verifier.initVerify(publicKey);
318:       verifier.update(signedData);</pre>

### Components to change

- Review and adapt these evidenced components: WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/WebAuthnSupport.java:316 (Signature, method verifySignature)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Preserve the lesson’s intended behavior; add a separate migrated example only if appropriate.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/WebAuthnSupport.java:316 (Signature, method verifySignature). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M007: Key lifecycle: EC

Scope: lesson/example. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/WebAuthnSupport.java:290 — EC / KeyFactory; method: toPublicKey
<pre>289:                                                               
290:         return KeyFactory.getInstance(&quot;EC&quot;)
291:             .generatePublic(new ECPublicKeySpec(new ECPoint(x, y), spec));
292:       }</pre>

### Components to change

- Review and adapt these evidenced components: WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/WebAuthnSupport.java:290 (KeyFactory, method toPublicKey)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Preserve the lesson’s intended behavior; add a separate migrated example only if appropriate.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/WebAuthnSupport.java:290 (KeyFactory, method toPublicKey). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M008: Key lifecycle: Ed25519

Scope: lesson/example. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/WebAuthnSupport.java:298 — Ed25519 / KeyFactory; method: toPublicKey
<pre>297:         byte[] encoded = concat(ED25519_X509_PREFIX, (byte[]) coseKey.get(-2L));
298:         return KeyFactory.getInstance(&quot;Ed25519&quot;).generatePublic(new X509EncodedKeySpec(encoded));
299:       }
300:       if (kty == 3 &amp;&amp; alg == RS256) {</pre>

### Components to change

- Review and adapt these evidenced components: WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/WebAuthnSupport.java:298 (KeyFactory, method toPublicKey)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Preserve the lesson’s intended behavior; add a separate migrated example only if appropriate.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/WebAuthnSupport.java:298 (KeyFactory, method toPublicKey). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M009: Key lifecycle: RSA

Scope: lesson/example. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/WebAuthnSupport.java:303 — RSA / KeyFactory; method: toPublicKey
<pre>302:         BigInteger exponent = new BigInteger(1, (byte[]) coseKey.get(-2L));
303:         return KeyFactory.getInstance(&quot;RSA&quot;)
304:             .generatePublic(new RSAPublicKeySpec(modulus, exponent));
305:       }</pre>

### Components to change

- Review and adapt these evidenced components: WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/WebAuthnSupport.java:303 (KeyFactory, method toPublicKey)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Preserve the lesson’s intended behavior; add a separate migrated example only if appropriate.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for WebGoat-main/src/main/java/org/owasp/webgoat/lessons/webauthn/WebAuthnSupport.java:303 (KeyFactory, method toPublicKey). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M010: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- WebGoat-main/src/it/java/org/owasp/webgoat/integration/JWTLessonIntegrationTest.java:252 — RSA / KeyPairGenerator; method: deleteTomThroughJkuClaim
<pre>251:   private void deleteTomThroughJkuClaim() throws NoSuchAlgorithmException {
252:     KeyPairGenerator keyPairGenerator = KeyPairGenerator.getInstance(&quot;RSA&quot;);
253:     keyPairGenerator.initialize(2048);
254:     KeyPair keyPair = keyPairGenerator.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: WebGoat-main/src/it/java/org/owasp/webgoat/integration/JWTLessonIntegrationTest.java:252 (KeyPairGenerator, method deleteTomThroughJkuClaim)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for WebGoat-main/src/it/java/org/owasp/webgoat/integration/JWTLessonIntegrationTest.java:252 (KeyPairGenerator, method deleteTomThroughJkuClaim). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M011: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- WebGoat-main/src/test/java/org/owasp/webgoat/lessons/jwt/claimmisuse/JWTHeaderJKUEndpointTest.java:51 — RSA / KeyPairGenerator; method: generateRsaKey
<pre>50:   private KeyPair generateRsaKey() throws Exception {
51:     KeyPairGenerator keyPairGenerator = KeyPairGenerator.getInstance(&quot;RSA&quot;);
52:     keyPairGenerator.initialize(2048);
53:     return keyPairGenerator.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: WebGoat-main/src/test/java/org/owasp/webgoat/lessons/jwt/claimmisuse/JWTHeaderJKUEndpointTest.java:51 (KeyPairGenerator, method generateRsaKey)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for WebGoat-main/src/test/java/org/owasp/webgoat/lessons/jwt/claimmisuse/JWTHeaderJKUEndpointTest.java:51 (KeyPairGenerator, method generateRsaKey). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

