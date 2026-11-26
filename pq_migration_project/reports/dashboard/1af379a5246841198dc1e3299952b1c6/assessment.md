# Application cryptography assessment

Archive: keycloak-main.zip
SHA-256: 8ec7c6fd1edb7342faf089b7d63bc824118f11d32559081c57c509301c173d6d

Verdict: **REVIEW_REQUIRED**

Future quantum crackability: **UNKNOWN from this source scan.** This report does not say that the application can or cannot be cracked. A source-name match is not proof of live use, and no match is not proof of safety.

Scanned 9732 supported files (8751 Java files). Found 164 source occurrences.

## Findings

| ID | Location | Context | API / algorithm | Review category |
|---|---|---|---|---|
| F0001 | keycloak-main/adapters/saml/core/src/main/java/org/keycloak/adapters/saml/config/PemUtils.java:145 | application/config; deployment unverified | KeyFactory / RSA | public-key-review |
| F0002 | keycloak-main/adapters/saml/core/src/main/java/org/keycloak/adapters/saml/config/PemUtils.java:159 | application/config; deployment unverified | KeyFactory / RSA | public-key-review |
| F0003 | keycloak-main/authz/client/src/test/java/org/keycloak/authorization/client/test/ECDSAAlgorithmTest.java:43 | test | KeyPairGenerator / EC | public-key-review |
| F0004 | keycloak-main/authz/client/src/test/java/org/keycloak/authorization/client/test/ECDSAAlgorithmTest.java:50 | test | Signature / &lt;dynamic&gt; | unresolved |
| F0005 | keycloak-main/common/src/main/java/org/keycloak/common/crypto/PemUtilsProvider.java:150 | application/config; deployment unverified | MessageDigest / &lt;dynamic&gt; | unresolved |
| F0006 | keycloak-main/common/src/main/java/org/keycloak/common/util/KeyUtils.java:70 | application/config; deployment unverified | KeyFactory / RSA | public-key-review |
| F0007 | keycloak-main/common/src/main/java/org/keycloak/common/util/KeyUtils.java:79 | application/config; deployment unverified | KeyPairGenerator / &lt;dynamic&gt; | unresolved |
| F0008 | keycloak-main/common/src/main/java/org/keycloak/common/util/KeyUtils.java:88 | application/config; deployment unverified | KeyPairGenerator / EC | public-key-review |
| F0009 | keycloak-main/common/src/main/java/org/keycloak/common/util/KeyUtils.java:100 | application/config; deployment unverified | MessageDigest / &lt;dynamic&gt; | unresolved |
| F0010 | keycloak-main/core/src/main/java/org/keycloak/crypto/AsymmetricSignatureSignerContext.java:51 | application/config; deployment unverified | Signature / &lt;dynamic&gt; | unresolved |
| F0011 | keycloak-main/core/src/main/java/org/keycloak/crypto/AsymmetricSignatureVerifierContext.java:60 | application/config; deployment unverified | Signature / &lt;dynamic&gt; | unresolved |
| F0012 | keycloak-main/core/src/main/java/org/keycloak/crypto/MacSignatureSignerContext.java:47 | application/config; deployment unverified | Mac / &lt;dynamic&gt; | unresolved |
| F0013 | keycloak-main/core/src/main/java/org/keycloak/crypto/MacSignatureVerifierContext.java:45 | application/config; deployment unverified | Mac / &lt;dynamic&gt; | unresolved |
| F0014 | keycloak-main/core/src/main/java/org/keycloak/jose/jwe/enc/AesCbcHmacShaEncryptionProvider.java:150 | application/config; deployment unverified | Mac / &lt;dynamic&gt; | unresolved |
| F0015 | keycloak-main/core/src/main/java/org/keycloak/jose/jwk/AKPUtils.java:32 | application/config; deployment unverified | KeyFactory / &lt;dynamic&gt; | unresolved |
| F0016 | keycloak-main/core/src/main/java/org/keycloak/jose/jwk/EdECUtilsImpl.java:108 | application/config; deployment unverified | KeyFactory / &lt;dynamic&gt; | unresolved |
| F0017 | keycloak-main/core/src/main/java/org/keycloak/jose/jwk/JWKParser.java:140 | application/config; deployment unverified | KeyFactory / RSA | public-key-review |
| F0018 | keycloak-main/core/src/main/java/org/keycloak/jose/jws/crypto/HMACProvider.java:53 | application/config; deployment unverified | Mac / &lt;dynamic&gt; | unresolved |
| F0019 | keycloak-main/core/src/main/java/org/keycloak/jose/jws/crypto/HashUtils.java:59 | application/config; deployment unverified | MessageDigest / &lt;dynamic&gt; | unresolved |
| F0020 | keycloak-main/core/src/main/java/org/keycloak/jose/jws/crypto/RSAProvider.java:57 | application/config; deployment unverified | Signature / &lt;dynamic&gt; | unresolved |
| F0021 | keycloak-main/core/src/test/java/org/keycloak/RSAVerifierTest.java:64 | test | KeyPairGenerator / RSA | public-key-review |
| F0022 | keycloak-main/core/src/test/java/org/keycloak/RSAVerifierTest.java:65 | test | KeyPairGenerator / RSA | public-key-review |
| F0023 | keycloak-main/core/src/test/java/org/keycloak/RSAVerifierTest.java:91 | test | KeyPairGenerator / RSA | public-key-review |
| F0024 | keycloak-main/core/src/test/java/org/keycloak/SkeletonKeyTokenTest.java:62 | test | KeyPairGenerator / RSA | public-key-review |
| F0025 | keycloak-main/core/src/test/java/org/keycloak/SkeletonKeyTokenTest.java:82 | test | KeyPairGenerator / RSA | public-key-review |
| F0026 | keycloak-main/core/src/test/java/org/keycloak/jose/jwk/AKPJWKTest.java:80 | test | KeyPairGenerator / &lt;dynamic&gt; | unresolved |
| F0027 | keycloak-main/core/src/test/java/org/keycloak/jose/jwk/JWKTest.java:285 | test | Signature / &lt;dynamic&gt; | unresolved |
| F0028 | keycloak-main/core/src/test/java/org/keycloak/jose/jwk/JWKTest.java:292 | test | Signature / &lt;dynamic&gt; | unresolved |
| F0029 | keycloak-main/core/src/test/java/org/keycloak/mdoc/MdocCredentialCreationAndSigningTest.java:201 | test | Signature / &lt;dynamic&gt; | unresolved |
| F0030 | keycloak-main/core/src/test/java/org/keycloak/sdjwt/TestSettings.java:166 | test | KeyFactory / EC | public-key-review |
| F0031 | keycloak-main/core/src/test/java/org/keycloak/sdjwt/TestSettings.java:192 | test | KeyFactory / EC | public-key-review |
| F0032 | keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/BCECDSACryptoProvider.java:82 | application/config; deployment unverified | KeyFactory / EC | public-key-review |
| F0033 | keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/BCEcdhEsAlgorithmProvider.java:132 | application/config; deployment unverified | KeyPairGenerator / EC | public-key-review |
| F0034 | keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/BCEcdhEsAlgorithmProvider.java:206 | application/config; deployment unverified | KeyFactory / EC | public-key-review |
| F0035 | keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/BCEcdhEsAlgorithmProvider.java:215 | application/config; deployment unverified | KeyAgreement / ECDH | public-key-review |
| F0036 | keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/DefaultCryptoProvider.java:131 | application/config; deployment unverified | KeyPairGenerator / &lt;dynamic&gt; | unresolved |
| F0037 | keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/DefaultCryptoProvider.java:137 | application/config; deployment unverified | KeyFactory / &lt;dynamic&gt; | unresolved |
| F0038 | keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/DefaultCryptoProvider.java:143 | application/config; deployment unverified | Cipher / AES/CBC/PKCS7Padding | symmetric-review |
| F0039 | keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/DefaultCryptoProvider.java:148 | application/config; deployment unverified | Cipher / AES/GCM/NoPadding | symmetric-review |
| F0040 | keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/DefaultCryptoProvider.java:153 | application/config; deployment unverified | SecretKeyFactory / &lt;dynamic&gt; | unresolved |
| F0041 | keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/DefaultCryptoProvider.java:185 | application/config; deployment unverified | Signature / &lt;dynamic&gt; | unresolved |
| F0042 | keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/DefaultRsaKeyEncryptionJWEAlgorithmProvider.java:36 | application/config; deployment unverified | Cipher / &lt;dynamic&gt; | unresolved |
| F0043 | keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/hash/Argon2PasswordHashProvider.java:127 | application/config; deployment unverified | PasswordEncoder / Argon2BytesGenerator | password-storage-review |
| F0044 | keycloak-main/crypto/default/src/test/java/org/keycloak/crypto/def/test/BCEcdhEsAlgorithmProviderTest.java:147 | test | KeyFactory / EC | public-key-review |
| F0045 | keycloak-main/crypto/default/src/test/java/org/keycloak/crypto/def/test/BCEcdhEsAlgorithmProviderTest.java:158 | test | KeyFactory / EC | public-key-review |
| F0046 | keycloak-main/crypto/default/src/test/java/org/keycloak/crypto/hash/BlockChunkManagerTest.java:67 | test | PasswordEncoder / Argon2BytesGenerator | password-storage-review |
| F0047 | keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/AesKeyWrapAlgorithmProvider.java:36 | application/config; deployment unverified | Cipher / AESWrap_128 | symmetric-review |
| F0048 | keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/AesKeyWrapAlgorithmProvider.java:43 | application/config; deployment unverified | Cipher / AESWrap_128 | symmetric-review |
| F0049 | keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/ElytronEcdhEsAlgorithmProvider.java:79 | application/config; deployment unverified | Cipher / &lt;dynamic&gt; | unresolved |
| F0050 | keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/ElytronEcdhEsAlgorithmProvider.java:112 | application/config; deployment unverified | Cipher / &lt;dynamic&gt; | unresolved |
| F0051 | keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/ElytronEcdhEsAlgorithmProvider.java:125 | application/config; deployment unverified | KeyPairGenerator / EC | public-key-review |
| F0052 | keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/ElytronEcdhEsAlgorithmProvider.java:183 | application/config; deployment unverified | KeyAgreement / ECDH | public-key-review |
| F0053 | keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/ElytronRsaKeyEncryptionJWEAlgorithmProvider.java:55 | application/config; deployment unverified | Cipher / &lt;dynamic&gt; | unresolved |
| F0054 | keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/WildFlyElytronProvider.java:128 | application/config; deployment unverified | KeyPairGenerator / &lt;dynamic&gt; | unresolved |
| F0055 | keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/WildFlyElytronProvider.java:138 | application/config; deployment unverified | KeyFactory / &lt;dynamic&gt; | unresolved |
| F0056 | keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/WildFlyElytronProvider.java:143 | application/config; deployment unverified | Cipher / AES/CBC/PKCS5Padding | symmetric-review |
| F0057 | keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/WildFlyElytronProvider.java:148 | application/config; deployment unverified | Cipher / AES/GCM/NoPadding | symmetric-review |
| F0058 | keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/WildFlyElytronProvider.java:153 | application/config; deployment unverified | SecretKeyFactory / &lt;dynamic&gt; | unresolved |
| F0059 | keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/WildFlyElytronProvider.java:184 | application/config; deployment unverified | Signature / RSASSA-PSS | public-key-review |
| F0060 | keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/WildFlyElytronProvider.java:200 | application/config; deployment unverified | Signature / &lt;dynamic&gt; | unresolved |
| F0061 | keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/CRLDistributionPointTest.java:124 | test | KeyPairGenerator / RSA | public-key-review |
| F0062 | keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/ElytronCertificateUtilsProviderTest.java:75 | test | KeyPairGenerator / RSA | public-key-review |
| F0063 | keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/ElytronHmacTest.java:41 | test | KeyGenerator / HmacSHA256 | hash/mac/key-review |
| F0064 | keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/ElytronOCSPPoviderTest.java:62 | test | KeyPairGenerator / RSA | public-key-review |
| F0065 | keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/ElytronSignatureAlgTest.java:28 | test | KeyPairGenerator / RSASSA-PSS | public-key-review |
| F0066 | keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/ElytronSignatureAlgTest.java:34 | test | KeyFactory / RSASSA-PSS | public-key-review |
| F0067 | keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/ElytronSignatureAlgTest.java:36 | test | Signature / RSASSA-PSS | public-key-review |
| F0068 | keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/BCFIPSECDSACryptoProvider.java:87 | application/config; deployment unverified | KeyFactory / EC | public-key-review |
| F0069 | keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/BCFIPSEcdhEsAlgorithmProvider.java:142 | application/config; deployment unverified | KeyPairGenerator / EC | public-key-review |
| F0070 | keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/BCFIPSEcdhEsAlgorithmProvider.java:212 | application/config; deployment unverified | KeyFactory / EC | public-key-review |
| F0071 | keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/FIPS1402Provider.java:198 | application/config; deployment unverified | KeyPairGenerator / &lt;dynamic&gt; | unresolved |
| F0072 | keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/FIPS1402Provider.java:203 | application/config; deployment unverified | KeyFactory / &lt;dynamic&gt; | unresolved |
| F0073 | keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/FIPS1402Provider.java:208 | application/config; deployment unverified | Cipher / AES/CBC/PKCS7Padding | symmetric-review |
| F0074 | keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/FIPS1402Provider.java:213 | application/config; deployment unverified | Cipher / AES/GCM/NoPadding | symmetric-review |
| F0075 | keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/FIPS1402Provider.java:218 | application/config; deployment unverified | SecretKeyFactory / &lt;dynamic&gt; | unresolved |
| F0076 | keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/FIPS1402Provider.java:245 | application/config; deployment unverified | Signature / &lt;dynamic&gt; | unresolved |
| F0077 | keycloak-main/crypto/fips1402/src/test/java/org/keycloak/crypto/fips/test/BCFIPSEcdhEsAlgorithmProviderTest.java:135 | test | KeyFactory / EC | public-key-review |
| F0078 | keycloak-main/crypto/fips1402/src/test/java/org/keycloak/crypto/fips/test/BCFIPSEcdhEsAlgorithmProviderTest.java:146 | test | KeyFactory / EC | public-key-review |
| F0079 | keycloak-main/crypto/fips1402/src/test/java/org/keycloak/crypto/fips/test/FIPS1402HmacTest.java:33 | test | SecretKeyFactory / HmacSHA256 | hash/mac/key-review |
| F0080 | keycloak-main/distribution/downloads/src/main/java/CopyDependencies.java:92 | application/config; deployment unverified | MessageDigest / MD5 | classical-crypto-review |
| F0081 | keycloak-main/distribution/downloads/src/main/java/CopyDependencies.java:93 | application/config; deployment unverified | MessageDigest / SHA-1 | classical-crypto-review |
| F0082 | keycloak-main/model/jpa/src/main/java/org/keycloak/storage/jpa/JpaHashUtils.java:44 | application/config; deployment unverified | MessageDigest / &lt;dynamic&gt; | unresolved |
| F0083 | keycloak-main/operator/src/main/java/org/keycloak/operator/Utils.java:120 | application/config; deployment unverified | MessageDigest / SHA-256 | hash/mac/key-review |
| F0084 | keycloak-main/saml-core-api/src/main/java/org/keycloak/dom/xmlsec/w3/xmldsig/DSAKeyValueType.java:211 | application/config; deployment unverified | KeyFactory / dsa | public-key-review |
| F0085 | keycloak-main/saml-core-api/src/main/java/org/keycloak/dom/xmlsec/w3/xmldsig/DSAKeyValueType.java:234 | application/config; deployment unverified | KeyFactory / dsa | public-key-review |
| F0086 | keycloak-main/saml-core-api/src/main/java/org/keycloak/dom/xmlsec/w3/xmldsig/RSAKeyValueType.java:103 | application/config; deployment unverified | KeyFactory / rsa | public-key-review |
| F0087 | keycloak-main/saml-core-api/src/main/java/org/keycloak/dom/xmlsec/w3/xmldsig/RSAKeyValueType.java:122 | application/config; deployment unverified | KeyFactory / rsa | public-key-review |
| F0088 | keycloak-main/saml-core/src/main/java/org/keycloak/saml/SignatureAlgorithm.java:87 | application/config; deployment unverified | Signature / &lt;dynamic&gt; | unresolved |
| F0089 | keycloak-main/saml-core/src/main/java/org/keycloak/saml/processing/core/saml/v2/util/SignatureUtil.java:212 | application/config; deployment unverified | Signature / &lt;dynamic&gt; | unresolved |
| F0090 | keycloak-main/saml-core/src/main/java/org/keycloak/saml/processing/core/saml/v2/util/SignatureUtil.java:214 | application/config; deployment unverified | Signature / &lt;dynamic&gt; | unresolved |
| F0091 | keycloak-main/saml-core/src/test/java/org/keycloak/saml/processing/api/saml/v2/sig/SAML2SignatureTest.java:46 | test | KeyPairGenerator / RSA | public-key-review |
| F0092 | keycloak-main/server-spi-private/src/main/java/org/keycloak/broker/provider/AbstractIdentityProvider.java:142 | application/config; deployment unverified | MessageDigest / SHA-256 | hash/mac/key-review |
| F0093 | keycloak-main/server-spi-private/src/main/java/org/keycloak/models/utils/SHAPasswordEncoder.java:60 | application/config; deployment unverified | MessageDigest / &lt;dynamic&gt; | unresolved |
| F0094 | keycloak-main/server-spi-private/src/main/java/org/keycloak/protocol/saml/util/ArtifactBindingUtils.java:48 | application/config; deployment unverified | MessageDigest / SHA-1 | classical-crypto-review |
| F0095 | keycloak-main/server-spi/src/main/java/org/keycloak/models/utils/HmacOTP.java:160 | application/config; deployment unverified | Mac / &lt;dynamic&gt; | unresolved |
| F0096 | keycloak-main/services/src/main/java/org/keycloak/cache/ComputedKey.java:34 | application/config; deployment unverified | MessageDigest / MD5 | classical-crypto-review |
| F0097 | keycloak-main/services/src/main/java/org/keycloak/keys/AbstractGeneratedEcKeyProviderFactory.java:117 | application/config; deployment unverified | KeyFactory / EC | public-key-review |
| F0098 | keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedEcdhKeyProvider.java:58 | application/config; deployment unverified | KeyFactory / EC | public-key-review |
| F0099 | keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedEcdsaKeyProvider.java:58 | application/config; deployment unverified | KeyFactory / EC | public-key-review |
| F0100 | keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedEddsaKeyProvider.java:51 | application/config; deployment unverified | KeyFactory / EdDSA | public-key-review |
| F0101 | keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedEddsaKeyProviderFactory.java:135 | application/config; deployment unverified | KeyFactory / EdDSA | public-key-review |
| F0102 | keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedMlDsaKeyProvider.java:43 | application/config; deployment unverified | KeyFactory / &lt;dynamic&gt; | unresolved |
| F0103 | keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedMlDsaKeyProviderFactory.java:131 | application/config; deployment unverified | KeyPairGenerator / &lt;dynamic&gt; | unresolved |
| F0104 | keycloak-main/services/src/main/java/org/keycloak/protocol/docker/DockerKeyIdentifier.java:37 | application/config; deployment unverified | MessageDigest / SHA-256 | hash/mac/key-review |
| F0105 | keycloak-main/services/src/main/java/org/keycloak/protocol/oid4vc/issuance/signing/vcdm/Ed255192018Suite.java:129 | application/config; deployment unverified | MessageDigest / SHA-256 | hash/mac/key-review |
| F0106 | keycloak-main/services/src/main/java/org/keycloak/protocol/oidc/mappers/SHA256PairwiseSubMapper.java:90 | application/config; deployment unverified | MessageDigest / &lt;dynamic&gt; | unresolved |
| F0107 | keycloak-main/services/src/main/java/org/keycloak/protocol/oidc/par/endpoints/AbstractParEndpoint.java:88 | application/config; deployment unverified | MessageDigest / SHA-256 | hash/mac/key-review |
| F0108 | keycloak-main/services/src/main/java/org/keycloak/services/clientpolicy/executor/PKCEEnforcerExecutor.java:230 | application/config; deployment unverified | MessageDigest / SHA-256 | hash/mac/key-review |
| F0109 | keycloak-main/services/src/main/java/org/keycloak/services/resources/IdentityBrokerService.java:283 | application/config; deployment unverified | MessageDigest / SHA-256 | hash/mac/key-review |
| F0110 | keycloak-main/services/src/main/java/org/keycloak/services/util/MtlsHoKTokenUtil.java:139 | application/config; deployment unverified | MessageDigest / &lt;dynamic&gt; | unresolved |
| F0111 | keycloak-main/services/src/main/java/org/keycloak/utils/BrokerUtil.java:44 | application/config; deployment unverified | MessageDigest / SHA-256 | hash/mac/key-review |
| F0112 | keycloak-main/services/src/test/java/org/keycloak/jose/jwk/ServerJWKTest.java:112 | test | Signature / &lt;dynamic&gt; | unresolved |
| F0113 | keycloak-main/services/src/test/java/org/keycloak/jose/jwk/ServerJWKTest.java:119 | test | Signature / &lt;dynamic&gt; | unresolved |
| F0114 | keycloak-main/services/src/test/java/org/keycloak/procotol/docker/installation/DockerKeyIdentifierTest.java:27 | test | KeyPairGenerator / RSA | public-key-review |
| F0115 | keycloak-main/services/src/test/java/org/keycloak/protocol/oid4vc/issuance/credentialbuilder/MdocCredentialBuilderTest.java:100 | test | KeyPairGenerator / EC | public-key-review |
| F0116 | keycloak-main/services/src/test/java/org/keycloak/protocol/oid4vc/issuance/credentialbuilder/MdocCredentialBuilderTest.java:124 | test | KeyPairGenerator / EC | public-key-review |
| F0117 | keycloak-main/services/src/test/java/org/keycloak/protocol/oid4vc/issuance/credentialbuilder/MdocCredentialBuilderTest.java:150 | test | KeyPairGenerator / EC | public-key-review |
| F0118 | keycloak-main/services/src/test/java/org/keycloak/protocol/oid4vc/issuance/credentialbuilder/MdocCredentialBuilderTest.java:292 | test | KeyPairGenerator / EC | public-key-review |
| F0119 | keycloak-main/services/src/test/java/org/keycloak/protocol/saml/SamlEncryptionTest.java:67 | test | KeyPairGenerator / RSA | public-key-review |
| F0120 | keycloak-main/services/src/test/java/org/keycloak/protocol/saml/SamlEncryptionTest.java:91 | test | Cipher / RSA/ECB/OAEPPadding | public-key-review |
| F0121 | keycloak-main/services/src/test/java/org/keycloak/protocol/saml/SamlProtocolTest.java:76 | test | KeyPairGenerator / RSA | public-key-review |
| F0122 | keycloak-main/services/src/test/java/org/keycloak/protocol/saml/SamlProtocolUtilsTest.java:61 | test | KeyPairGenerator / RSA | public-key-review |
| F0123 | keycloak-main/tests/base/src/test/java/org/keycloak/tests/broker/trust/TrustMaterialIdentityProviderTest.java:321 | test | KeyPairGenerator / RSA | public-key-review |
| F0124 | keycloak-main/tests/base/src/test/java/org/keycloak/tests/client/OIDCJwksClientRegistrationTest.java:189 | test | KeyPairGenerator / RSA | public-key-review |
| F0125 | keycloak-main/tests/base/src/test/java/org/keycloak/tests/keys/GeneratedEcdhKeyProviderTest.java:311 | test | KeyFactory / EC | public-key-review |
| F0126 | keycloak-main/tests/base/src/test/java/org/keycloak/tests/keys/GeneratedEcdsaKeyProviderTest.java:239 | test | KeyFactory / EC | public-key-review |
| F0127 | keycloak-main/tests/base/src/test/java/org/keycloak/tests/keys/GeneratedMlDsaKeyProviderTest.java:165 | test | Signature / ML-DSA | pqc-reference |
| F0128 | keycloak-main/tests/base/src/test/java/org/keycloak/tests/keys/GeneratedMlDsaKeyProviderTest.java:170 | test | Signature / ML-DSA | pqc-reference |
| F0129 | keycloak-main/tests/base/src/test/java/org/keycloak/tests/model/CredentialConcurrencyTest.java:161 | test | KeyPairGenerator / EC | public-key-review |
| F0130 | keycloak-main/tests/base/src/test/java/org/keycloak/tests/model/CredentialConcurrencyTest.java:284 | test | MessageDigest / SHA-256 | hash/mac/key-review |
| F0131 | keycloak-main/tests/base/src/test/java/org/keycloak/tests/model/CredentialConcurrencyTest.java:287 | test | Signature / SHA256withECDSA | public-key-review |
| F0132 | keycloak-main/tests/base/src/test/java/org/keycloak/tests/oauth/RefreshTokenTest.java:536 | test | KeyPairGenerator / RSA | public-key-review |
| F0133 | keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/MdocTestSigningKey.java:60 | test | KeyPairGenerator / EC | public-key-review |
| F0134 | keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/OID4VCIssuerEndpointEncryptionTest.java:379 | test | KeyPairGenerator / RSA | public-key-review |
| F0135 | keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/OID4VCIssuerTestBase.java:410 | test | KeyPairGenerator / RSA | public-key-review |
| F0136 | keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/OID4VCIssuerTestBase.java:674 | test | KeyPairGenerator / RSA | public-key-review |
| F0137 | keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/OID4VCProofTestUtils.java:144 | test | KeyPairGenerator / EC | public-key-review |
| F0138 | keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/OID4VCProofTestUtils.java:163 | test | KeyPairGenerator / RSA | public-key-review |
| F0139 | keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/abca/OIDCAttestationBasedClientAuthenticationTest.java:226 | test | KeyPairGenerator / RSA | public-key-review |
| F0140 | keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/abca/OIDCAttestationBasedClientAuthenticationTest.java:241 | test | KeyPairGenerator / RSA | public-key-review |
| F0141 | keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/credentialbuilder/CredentialBuilderTest.java:41 | test | KeyPairGenerator / RSA | public-key-review |
| F0142 | keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/credentialbuilder/JwtCredentialBuilderTest.java:125 | test | KeyPairGenerator / RSA | public-key-review |
| F0143 | keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/credentialbuilder/SdJwtCredentialBuilderTest.java:202 | test | KeyPairGenerator / EC | public-key-review |
| F0144 | keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/signing/OID4VCKeyAttestationTest.java:159 | test | KeyPairGenerator / EC | public-key-review |
| F0145 | keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/signing/OID4VCKeyAttestationTest.java:1354 | test | KeyPairGenerator / EC | public-key-review |
| F0146 | keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/signing/OID4VCKeyAttestationTest.java:1605 | test | KeyPairGenerator / EC | public-key-review |
| F0147 | keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/signing/SdJwtCredentialSignerTest.java:450 | test | KeyPairGenerator / RSA | public-key-review |
| F0148 | keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/presentation/OID4VPTrustMaterialDelegationTest.java:333 | test | KeyPairGenerator / EC | public-key-review |
| F0149 | keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/presentation/OID4VPVerifierTestBase.java:123 | test | KeyPairGenerator / &lt;dynamic&gt; | unresolved |
| F0150 | keycloak-main/tests/base/src/test/java/org/keycloak/tests/saml/AbstractSamlTest.java:70 | test | KeyFactory / RSA | public-key-review |
| F0151 | keycloak-main/tests/conformance/src/test/java/org/keycloak/tests/conformance/ConformanceSigningKey.java:129 | test | KeyPairGenerator / EC | public-key-review |
| F0152 | keycloak-main/tests/conformance/src/test/java/org/keycloak/tests/conformance/vci/VciTestSigningKey.java:87 | test | KeyPairGenerator / EC | public-key-review |
| F0153 | keycloak-main/tests/utils/src/main/java/org/keycloak/tests/utils/KeyUtils.java:71 | test | KeyGenerator / &lt;dynamic&gt; | unresolved |
| F0154 | keycloak-main/testsuite/integration-arquillian/tests/base/src/main/java/org/keycloak/testsuite/util/KeyUtils.java:71 | test | KeyGenerator / &lt;dynamic&gt; | unresolved |
| F0155 | keycloak-main/testsuite/integration-arquillian/tests/base/src/main/java/org/keycloak/testsuite/util/MutualTLSUtils.java:143 | test | MessageDigest / &lt;dynamic&gt; | unresolved |
| F0156 | keycloak-main/testsuite/integration-arquillian/tests/base/src/main/java/org/keycloak/testsuite/util/TokenSignatureUtil.java:180 | test | KeyFactory / &lt;dynamic&gt; | unresolved |
| F0157 | keycloak-main/testsuite/integration-arquillian/tests/base/src/test/java/org/keycloak/testsuite/forms/PasswordHashingTest.java:382 | test | SecretKeyFactory / &lt;dynamic&gt; | unresolved |
| F0158 | keycloak-main/testsuite/integration-arquillian/tests/base/src/test/java/org/keycloak/testsuite/forms/PasswordHashingTest.java:396 | test | PasswordEncoder / Argon2BytesGenerator | password-storage-review |
| F0159 | keycloak-main/testsuite/integration-arquillian/tests/base/src/test/java/org/keycloak/testsuite/oauth/OAuthProofKeyForCodeExchangeTest.java:403 | test | MessageDigest / SHA-256 | hash/mac/key-review |
| F0160 | keycloak-main/testsuite/integration-arquillian/tests/base/src/test/java/org/keycloak/testsuite/saml/AbstractSamlTest.java:89 | test | KeyFactory / RSA | public-key-review |
| F0161 | keycloak-main/testsuite/integration-arquillian/tests/base/src/test/java/org/keycloak/testsuite/saml/ArtifactBindingTest.java:196 | test | MessageDigest / SHA-1 | classical-crypto-review |
| F0162 | keycloak-main/testsuite/integration-arquillian/tests/base/src/test/java/org/keycloak/testsuite/saml/ArtifactBindingTest.java:475 | test | MessageDigest / SHA-1 | classical-crypto-review |
| F0163 | keycloak-main/testsuite/integration-arquillian/tests/base/src/test/java/org/keycloak/testsuite/util/LogoutTokenUtil.java:46 | test | Signature / &lt;dynamic&gt; | unresolved |
| F0164 | keycloak-main/testsuite/integration-arquillian/tests/base/src/test/java/org/keycloak/testsuite/util/RealmManager.java:82 | test | KeyPairGenerator / RSA | public-key-review |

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

Skipped files: 3868; reasons and per-finding recommendations are in assessment.json.

References: [NIST ML-KEM](https://csrc.nist.gov/pubs/fips/203/final), [NIST ML-DSA](https://csrc.nist.gov/pubs/fips/204/final).

# Application-specific migration roadmap

Work packages group same-file, same-family, same-purpose findings. Deployment and asset boundaries need confirmation. Lessons/examples/tests are separate from production candidates. QES and dates require verified inventory; use the existing CSV planner.

Only evidenced direct local key flow creates prerequisite edges. Cross-file calls, aliases, dynamic dispatch and external dependencies need confirmation.

## Provisional migration priority

No confirmed production PQ migration candidates

A source ZIP alone cannot confirm production deployment. Possible candidates are provisional; empty confirmed scope is not a safety verdict.

Source-only policy v1: keep scopes separate. Within each scope, known classical public-key operations with an identifiable purpose precede key-lifecycle investigation, then unresolved algorithms. Within the same class, directly annotated endpoint methods precede calls without that clue. These are investigation/migration preparation priorities, not measured risk. Promote prerequisites to the earliest dependent tier and order them first. Equal evidence stays tied. Filenames and occurrence counts never break ties. No criticality, retention, internet exposure, effort, QES or dates are inferred.

### possible production candidates

- **Priority 1 — tied; relative priority needs confirmation — M018**: Key agreement: ECDH. Locations: keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/BCEcdhEsAlgorithmProvider.java:215
  Reason: Known classical public-key algorithm with an identifiable key agreement purpose.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Evaluate a supported ML-KEM-based or hybrid protocol; confirm protocol and provider support first.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 1 — tied; relative priority needs confirmation — M023**: Key agreement: ECDH. Locations: keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/ElytronEcdhEsAlgorithmProvider.java:183
  Reason: Known classical public-key algorithm with an identifiable key agreement purpose.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Evaluate a supported ML-KEM-based or hybrid protocol; confirm protocol and provider support first.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 1 — tied; relative priority needs confirmation — M027**: Signature: RSASSA-PSS. Locations: keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/WildFlyElytronProvider.java:184
  Reason: Known classical public-key algorithm with an identifiable signature purpose.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Evaluate ML-DSA or SLH-DSA only where the signature protocol and all verifiers support it; no direct string substitution.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 2 — tied; relative priority needs confirmation — M001**: Key lifecycle: RSA. Locations: keycloak-main/adapters/saml/core/src/main/java/org/keycloak/adapters/saml/config/PemUtils.java:145; keycloak-main/adapters/saml/core/src/main/java/org/keycloak/adapters/saml/config/PemUtils.java:159
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 2 — tied; relative priority needs confirmation — M004**: Key lifecycle: EC. Locations: keycloak-main/common/src/main/java/org/keycloak/common/util/KeyUtils.java:88
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 2 — tied; relative priority needs confirmation — M005**: Key lifecycle: RSA. Locations: keycloak-main/common/src/main/java/org/keycloak/common/util/KeyUtils.java:70
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 2 — tied; relative priority needs confirmation — M013**: Key lifecycle: RSA. Locations: keycloak-main/core/src/main/java/org/keycloak/jose/jwk/JWKParser.java:140
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 2 — tied; relative priority needs confirmation — M017**: Key lifecycle: EC. Locations: keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/BCECDSACryptoProvider.java:82
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 2 — tied; relative priority needs confirmation — M019**: Key lifecycle: EC. Locations: keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/BCEcdhEsAlgorithmProvider.java:132; keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/BCEcdhEsAlgorithmProvider.java:206
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 2 — tied; relative priority needs confirmation — M024**: Key lifecycle: EC. Locations: keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/ElytronEcdhEsAlgorithmProvider.java:125
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 2 — tied; relative priority needs confirmation — M028**: Key lifecycle: EC. Locations: keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/BCFIPSECDSACryptoProvider.java:87
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 2 — tied; relative priority needs confirmation — M029**: Key lifecycle: EC. Locations: keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/BCFIPSEcdhEsAlgorithmProvider.java:142; keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/BCFIPSEcdhEsAlgorithmProvider.java:212
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 2 — tied; relative priority needs confirmation — M032**: Key lifecycle: dsa. Locations: keycloak-main/saml-core-api/src/main/java/org/keycloak/dom/xmlsec/w3/xmldsig/DSAKeyValueType.java:211; keycloak-main/saml-core-api/src/main/java/org/keycloak/dom/xmlsec/w3/xmldsig/DSAKeyValueType.java:234
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 2 — tied; relative priority needs confirmation — M033**: Key lifecycle: rsa. Locations: keycloak-main/saml-core-api/src/main/java/org/keycloak/dom/xmlsec/w3/xmldsig/RSAKeyValueType.java:103; keycloak-main/saml-core-api/src/main/java/org/keycloak/dom/xmlsec/w3/xmldsig/RSAKeyValueType.java:122
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 2 — tied; relative priority needs confirmation — M038**: Key lifecycle: EC. Locations: keycloak-main/services/src/main/java/org/keycloak/keys/AbstractGeneratedEcKeyProviderFactory.java:117
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 2 — tied; relative priority needs confirmation — M039**: Key lifecycle: EC. Locations: keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedEcdhKeyProvider.java:58
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 2 — tied; relative priority needs confirmation — M040**: Key lifecycle: EC. Locations: keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedEcdsaKeyProvider.java:58
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 2 — tied; relative priority needs confirmation — M041**: Key lifecycle: EdDSA. Locations: keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedEddsaKeyProvider.java:51
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 2 — tied; relative priority needs confirmation — M042**: Key lifecycle: EdDSA. Locations: keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedEddsaKeyProviderFactory.java:135
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 3 — tied; relative priority needs confirmation — M002**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/common/src/main/java/org/keycloak/common/crypto/PemUtilsProvider.java:150
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 3 — tied; relative priority needs confirmation — M003**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/common/src/main/java/org/keycloak/common/util/KeyUtils.java:79; keycloak-main/common/src/main/java/org/keycloak/common/util/KeyUtils.java:100
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 3 — tied; relative priority needs confirmation — M006**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/core/src/main/java/org/keycloak/crypto/AsymmetricSignatureSignerContext.java:51
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 3 — tied; relative priority needs confirmation — M007**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/core/src/main/java/org/keycloak/crypto/AsymmetricSignatureVerifierContext.java:60
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 3 — tied; relative priority needs confirmation — M008**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/core/src/main/java/org/keycloak/crypto/MacSignatureSignerContext.java:47
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 3 — tied; relative priority needs confirmation — M009**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/core/src/main/java/org/keycloak/crypto/MacSignatureVerifierContext.java:45
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 3 — tied; relative priority needs confirmation — M010**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/core/src/main/java/org/keycloak/jose/jwe/enc/AesCbcHmacShaEncryptionProvider.java:150
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 3 — tied; relative priority needs confirmation — M011**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/core/src/main/java/org/keycloak/jose/jwk/AKPUtils.java:32
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 3 — tied; relative priority needs confirmation — M012**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/core/src/main/java/org/keycloak/jose/jwk/EdECUtilsImpl.java:108
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 3 — tied; relative priority needs confirmation — M014**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/core/src/main/java/org/keycloak/jose/jws/crypto/HMACProvider.java:53
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 3 — tied; relative priority needs confirmation — M015**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/core/src/main/java/org/keycloak/jose/jws/crypto/HashUtils.java:59
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 3 — tied; relative priority needs confirmation — M016**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/core/src/main/java/org/keycloak/jose/jws/crypto/RSAProvider.java:57
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 3 — tied; relative priority needs confirmation — M020**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/DefaultCryptoProvider.java:131; keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/DefaultCryptoProvider.java:137; keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/DefaultCryptoProvider.java:153; keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/DefaultCryptoProvider.java:185
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 3 — tied; relative priority needs confirmation — M021**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/DefaultRsaKeyEncryptionJWEAlgorithmProvider.java:36
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 3 — tied; relative priority needs confirmation — M022**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/ElytronEcdhEsAlgorithmProvider.java:79; keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/ElytronEcdhEsAlgorithmProvider.java:112
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 3 — tied; relative priority needs confirmation — M025**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/ElytronRsaKeyEncryptionJWEAlgorithmProvider.java:55
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 3 — tied; relative priority needs confirmation — M026**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/WildFlyElytronProvider.java:128; keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/WildFlyElytronProvider.java:138; keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/WildFlyElytronProvider.java:153; keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/WildFlyElytronProvider.java:200
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 3 — tied; relative priority needs confirmation — M030**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/FIPS1402Provider.java:198; keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/FIPS1402Provider.java:203; keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/FIPS1402Provider.java:218; keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/FIPS1402Provider.java:245
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 3 — tied; relative priority needs confirmation — M031**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/model/jpa/src/main/java/org/keycloak/storage/jpa/JpaHashUtils.java:44
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 3 — tied; relative priority needs confirmation — M034**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/saml-core/src/main/java/org/keycloak/saml/SignatureAlgorithm.java:87
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 3 — tied; relative priority needs confirmation — M035**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/saml-core/src/main/java/org/keycloak/saml/processing/core/saml/v2/util/SignatureUtil.java:212; keycloak-main/saml-core/src/main/java/org/keycloak/saml/processing/core/saml/v2/util/SignatureUtil.java:214
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 3 — tied; relative priority needs confirmation — M036**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/server-spi-private/src/main/java/org/keycloak/models/utils/SHAPasswordEncoder.java:60
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 3 — tied; relative priority needs confirmation — M037**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/server-spi/src/main/java/org/keycloak/models/utils/HmacOTP.java:160
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 3 — tied; relative priority needs confirmation — M043**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedMlDsaKeyProvider.java:43
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 3 — tied; relative priority needs confirmation — M044**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedMlDsaKeyProviderFactory.java:131
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 3 — tied; relative priority needs confirmation — M045**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/services/src/main/java/org/keycloak/protocol/oidc/mappers/SHA256PairwiseSubMapper.java:90
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

- **Priority 3 — tied; relative priority needs confirmation — M046**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/services/src/main/java/org/keycloak/services/util/MtlsHoKTokenUtil.java:139
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Application source path only; deployed execution is unverified.

### lessons/examples

No tasks in this scope.

### tests

- **Priority 1 — tied; relative priority needs confirmation — M060**: Signature: RSASSA-PSS. Locations: keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/ElytronSignatureAlgTest.java:36
  Reason: Known classical public-key algorithm with an identifiable signature purpose.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Evaluate ML-DSA or SLH-DSA only where the signature protocol and all verifiers support it; no direct string substitution.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 1 — tied; relative priority needs confirmation — M066**: Rsa encryption or wrapping: RSA/ECB/OAEPPadding. Locations: keycloak-main/services/src/test/java/org/keycloak/protocol/saml/SamlEncryptionTest.java:91
  Reason: Known classical public-key algorithm with an identifiable RSA encryption or wrapping purpose.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Evaluate an envelope redesign using supported ML-KEM key establishment and authenticated symmetric encryption; ML-KEM does not directly encrypt data.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 1 — tied; relative priority needs confirmation — M075**: Signature: SHA256withECDSA. Locations: keycloak-main/tests/base/src/test/java/org/keycloak/tests/model/CredentialConcurrencyTest.java:287
  Reason: Known classical public-key algorithm with an identifiable signature purpose.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Evaluate ML-DSA or SLH-DSA only where the signature protocol and all verifiers support it; no direct string substitution.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M048**: Key lifecycle: EC. Locations: keycloak-main/authz/client/src/test/java/org/keycloak/authorization/client/test/ECDSAAlgorithmTest.java:43
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M049**: Key lifecycle: RSA. Locations: keycloak-main/core/src/test/java/org/keycloak/RSAVerifierTest.java:64; keycloak-main/core/src/test/java/org/keycloak/RSAVerifierTest.java:65; keycloak-main/core/src/test/java/org/keycloak/RSAVerifierTest.java:91
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M050**: Key lifecycle: RSA. Locations: keycloak-main/core/src/test/java/org/keycloak/SkeletonKeyTokenTest.java:62; keycloak-main/core/src/test/java/org/keycloak/SkeletonKeyTokenTest.java:82
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M054**: Key lifecycle: EC. Locations: keycloak-main/core/src/test/java/org/keycloak/sdjwt/TestSettings.java:166; keycloak-main/core/src/test/java/org/keycloak/sdjwt/TestSettings.java:192
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M055**: Key lifecycle: EC. Locations: keycloak-main/crypto/default/src/test/java/org/keycloak/crypto/def/test/BCEcdhEsAlgorithmProviderTest.java:147; keycloak-main/crypto/default/src/test/java/org/keycloak/crypto/def/test/BCEcdhEsAlgorithmProviderTest.java:158
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M056**: Key lifecycle: RSA. Locations: keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/CRLDistributionPointTest.java:124
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M057**: Key lifecycle: RSA. Locations: keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/ElytronCertificateUtilsProviderTest.java:75
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M058**: Key lifecycle: RSA. Locations: keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/ElytronOCSPPoviderTest.java:62
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M059**: Key lifecycle: RSASSA-PSS. Locations: keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/ElytronSignatureAlgTest.java:28; keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/ElytronSignatureAlgTest.java:34
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M061**: Key lifecycle: EC. Locations: keycloak-main/crypto/fips1402/src/test/java/org/keycloak/crypto/fips/test/BCFIPSEcdhEsAlgorithmProviderTest.java:135; keycloak-main/crypto/fips1402/src/test/java/org/keycloak/crypto/fips/test/BCFIPSEcdhEsAlgorithmProviderTest.java:146
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M062**: Key lifecycle: RSA. Locations: keycloak-main/saml-core/src/test/java/org/keycloak/saml/processing/api/saml/v2/sig/SAML2SignatureTest.java:46
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M064**: Key lifecycle: RSA. Locations: keycloak-main/services/src/test/java/org/keycloak/procotol/docker/installation/DockerKeyIdentifierTest.java:27
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M065**: Key lifecycle: EC. Locations: keycloak-main/services/src/test/java/org/keycloak/protocol/oid4vc/issuance/credentialbuilder/MdocCredentialBuilderTest.java:100; keycloak-main/services/src/test/java/org/keycloak/protocol/oid4vc/issuance/credentialbuilder/MdocCredentialBuilderTest.java:124; keycloak-main/services/src/test/java/org/keycloak/protocol/oid4vc/issuance/credentialbuilder/MdocCredentialBuilderTest.java:150; keycloak-main/services/src/test/java/org/keycloak/protocol/oid4vc/issuance/credentialbuilder/MdocCredentialBuilderTest.java:292
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M067**: Key lifecycle: RSA. Locations: keycloak-main/services/src/test/java/org/keycloak/protocol/saml/SamlEncryptionTest.java:67
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M068**: Key lifecycle: RSA. Locations: keycloak-main/services/src/test/java/org/keycloak/protocol/saml/SamlProtocolTest.java:76
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M069**: Key lifecycle: RSA. Locations: keycloak-main/services/src/test/java/org/keycloak/protocol/saml/SamlProtocolUtilsTest.java:61
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M070**: Key lifecycle: RSA. Locations: keycloak-main/tests/base/src/test/java/org/keycloak/tests/broker/trust/TrustMaterialIdentityProviderTest.java:321
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M071**: Key lifecycle: RSA. Locations: keycloak-main/tests/base/src/test/java/org/keycloak/tests/client/OIDCJwksClientRegistrationTest.java:189
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M072**: Key lifecycle: EC. Locations: keycloak-main/tests/base/src/test/java/org/keycloak/tests/keys/GeneratedEcdhKeyProviderTest.java:311
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M073**: Key lifecycle: EC. Locations: keycloak-main/tests/base/src/test/java/org/keycloak/tests/keys/GeneratedEcdsaKeyProviderTest.java:239
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M074**: Key lifecycle: EC. Locations: keycloak-main/tests/base/src/test/java/org/keycloak/tests/model/CredentialConcurrencyTest.java:161
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M076**: Key lifecycle: RSA. Locations: keycloak-main/tests/base/src/test/java/org/keycloak/tests/oauth/RefreshTokenTest.java:536
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M077**: Key lifecycle: EC. Locations: keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/MdocTestSigningKey.java:60
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M078**: Key lifecycle: RSA. Locations: keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/OID4VCIssuerEndpointEncryptionTest.java:379
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M079**: Key lifecycle: RSA. Locations: keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/OID4VCIssuerTestBase.java:410; keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/OID4VCIssuerTestBase.java:674
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M080**: Key lifecycle: EC. Locations: keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/OID4VCProofTestUtils.java:144
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M081**: Key lifecycle: RSA. Locations: keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/OID4VCProofTestUtils.java:163
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M082**: Key lifecycle: RSA. Locations: keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/abca/OIDCAttestationBasedClientAuthenticationTest.java:226; keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/abca/OIDCAttestationBasedClientAuthenticationTest.java:241
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M083**: Key lifecycle: RSA. Locations: keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/credentialbuilder/CredentialBuilderTest.java:41
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M084**: Key lifecycle: RSA. Locations: keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/credentialbuilder/JwtCredentialBuilderTest.java:125
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M085**: Key lifecycle: EC. Locations: keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/credentialbuilder/SdJwtCredentialBuilderTest.java:202
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M086**: Key lifecycle: EC. Locations: keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/signing/OID4VCKeyAttestationTest.java:159; keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/signing/OID4VCKeyAttestationTest.java:1354; keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/signing/OID4VCKeyAttestationTest.java:1605
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M087**: Key lifecycle: RSA. Locations: keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/signing/SdJwtCredentialSignerTest.java:450
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M088**: Key lifecycle: EC. Locations: keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/presentation/OID4VPTrustMaterialDelegationTest.java:333
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M090**: Key lifecycle: RSA. Locations: keycloak-main/tests/base/src/test/java/org/keycloak/tests/saml/AbstractSamlTest.java:70
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M091**: Key lifecycle: EC. Locations: keycloak-main/tests/conformance/src/test/java/org/keycloak/tests/conformance/ConformanceSigningKey.java:129
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M092**: Key lifecycle: EC. Locations: keycloak-main/tests/conformance/src/test/java/org/keycloak/tests/conformance/vci/VciTestSigningKey.java:87
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M098**: Key lifecycle: RSA. Locations: keycloak-main/testsuite/integration-arquillian/tests/base/src/test/java/org/keycloak/testsuite/saml/AbstractSamlTest.java:89
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 2 — tied; relative priority needs confirmation — M100**: Key lifecycle: RSA. Locations: keycloak-main/testsuite/integration-arquillian/tests/base/src/test/java/org/keycloak/testsuite/util/RealmManager.java:82
  Reason: Known classical key material, but its final use needs investigation.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 3 — tied; relative priority needs confirmation — M047**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/authz/client/src/test/java/org/keycloak/authorization/client/test/ECDSAAlgorithmTest.java:50
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 3 — tied; relative priority needs confirmation — M051**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/core/src/test/java/org/keycloak/jose/jwk/AKPJWKTest.java:80
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 3 — tied; relative priority needs confirmation — M052**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/core/src/test/java/org/keycloak/jose/jwk/JWKTest.java:285; keycloak-main/core/src/test/java/org/keycloak/jose/jwk/JWKTest.java:292
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 3 — tied; relative priority needs confirmation — M053**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/core/src/test/java/org/keycloak/mdoc/MdocCredentialCreationAndSigningTest.java:201
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 3 — tied; relative priority needs confirmation — M063**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/services/src/test/java/org/keycloak/jose/jwk/ServerJWKTest.java:112; keycloak-main/services/src/test/java/org/keycloak/jose/jwk/ServerJWKTest.java:119
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 3 — tied; relative priority needs confirmation — M089**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/presentation/OID4VPVerifierTestBase.java:123
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 3 — tied; relative priority needs confirmation — M093**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/tests/utils/src/main/java/org/keycloak/tests/utils/KeyUtils.java:71
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 3 — tied; relative priority needs confirmation — M094**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/testsuite/integration-arquillian/tests/base/src/main/java/org/keycloak/testsuite/util/KeyUtils.java:71
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 3 — tied; relative priority needs confirmation — M095**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/testsuite/integration-arquillian/tests/base/src/main/java/org/keycloak/testsuite/util/MutualTLSUtils.java:143
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 3 — tied; relative priority needs confirmation — M096**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/testsuite/integration-arquillian/tests/base/src/main/java/org/keycloak/testsuite/util/TokenSignatureUtil.java:180
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 3 — tied; relative priority needs confirmation — M097**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/testsuite/integration-arquillian/tests/base/src/test/java/org/keycloak/testsuite/forms/PasswordHashingTest.java:382
  Reason: Algorithm or quantum relevance unresolved; confirm before selecting a migration.No directly associated endpoint annotation was detected; this is not evidence of no exposure.
  Strategy: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
  Confirmations: Confirm deployed execution and asset ownership. Confirm actual algorithm, purpose and provider. Confirm endpoint reachability, authentication and deployment configuration. Confirm runtime dependencies and compatibility before rollout. Supply verified retention, criticality, exposure and effort only if using the optional QES planner.

  Confidence: provisional source evidence; deployment and business priority unverified
  Production evidence: Test/educational path; not a confirmed production asset.

- **Priority 3 — tied; relative priority needs confirmation — M099**: Resolve algorithm: &lt;dynamic&gt;. Locations: keycloak-main/testsuite/integration-arquillian/tests/base/src/test/java/org/keycloak/testsuite/util/LogoutTokenUtil.java:46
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

- keycloak-main/adapters/saml/core/src/main/java/org/keycloak/adapters/saml/config/PemUtils.java:145 — RSA / KeyFactory; method: decodePrivateKey
<pre>144:                 new PKCS8EncodedKeySpec(der);
145:         KeyFactory kf = KeyFactory.getInstance(&quot;RSA&quot;, CryptoConstants.BC_PROVIDER_ID);
146:         return kf.generatePrivate(spec);
147:     }</pre>
- keycloak-main/adapters/saml/core/src/main/java/org/keycloak/adapters/saml/config/PemUtils.java:159 — RSA / KeyFactory; method: decodePublicKey
<pre>158:                 new X509EncodedKeySpec(der);
159:         KeyFactory kf = KeyFactory.getInstance(&quot;RSA&quot;, CryptoConstants.BC_PROVIDER_ID);
160:         return kf.generatePublic(spec);
161:     }</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/adapters/saml/core/src/main/java/org/keycloak/adapters/saml/config/PemUtils.java:145 (KeyFactory, method decodePrivateKey); keycloak-main/adapters/saml/core/src/main/java/org/keycloak/adapters/saml/config/PemUtils.java:159 (KeyFactory, method decodePublicKey)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/adapters/saml/core/src/main/java/org/keycloak/adapters/saml/config/PemUtils.java:145 (KeyFactory, method decodePrivateKey); keycloak-main/adapters/saml/core/src/main/java/org/keycloak/adapters/saml/config/PemUtils.java:159 (KeyFactory, method decodePublicKey). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M002: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: MessageDigest is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/common/src/main/java/org/keycloak/common/crypto/PemUtilsProvider.java:150 — &lt;dynamic&gt; / MessageDigest; method: generateThumbprintBytes
<pre>149:     private byte[] generateThumbprintBytes(String[] certChain, String encoding) throws NoSuchAlgorithmException {
150:         return MessageDigest.getInstance(encoding).digest(pemToDer(certChain[0]));
151:     }
152: </pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/common/src/main/java/org/keycloak/common/crypto/PemUtilsProvider.java:150 (MessageDigest, method generateThumbprintBytes)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/common/src/main/java/org/keycloak/common/crypto/PemUtilsProvider.java:150 (MessageDigest, method generateThumbprintBytes). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M003: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: KeyPairGenerator is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/common/src/main/java/org/keycloak/common/util/KeyUtils.java:79 — &lt;dynamic&gt; / KeyPairGenerator; method: generateEddsaKeyPair
<pre>78:         try {
79:             KeyPairGenerator keyGen = KeyPairGenerator.getInstance(curveName);
80:             return keyGen.generateKeyPair();
81:         } catch (Exception e) {</pre>
- keycloak-main/common/src/main/java/org/keycloak/common/util/KeyUtils.java:100 — &lt;dynamic&gt; / MessageDigest; method: createKeyId
<pre>99:         try {
100:             return Base64Url.encode(MessageDigest.getInstance(DEFAULT_MESSAGE_DIGEST).digest(key.getEncoded()));
101:         } catch (NoSuchAlgorithmException e) {
102:             throw new RuntimeException(e);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/common/src/main/java/org/keycloak/common/util/KeyUtils.java:79 (KeyPairGenerator, method generateEddsaKeyPair); keycloak-main/common/src/main/java/org/keycloak/common/util/KeyUtils.java:100 (MessageDigest, method createKeyId)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/common/src/main/java/org/keycloak/common/util/KeyUtils.java:79 (KeyPairGenerator, method generateEddsaKeyPair); keycloak-main/common/src/main/java/org/keycloak/common/util/KeyUtils.java:100 (MessageDigest, method createKeyId). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M004: Key lifecycle: EC

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/common/src/main/java/org/keycloak/common/util/KeyUtils.java:88 — EC / KeyPairGenerator; method: generateEcKeyPair
<pre>87:         try {
88:             KeyPairGenerator keyGen = KeyPairGenerator.getInstance(&quot;EC&quot;);
89:             SecureRandom randomGen = new SecureRandom();
90:             ECGenParameterSpec ecSpec = new ECGenParameterSpec(keySpecName);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/common/src/main/java/org/keycloak/common/util/KeyUtils.java:88 (KeyPairGenerator, method generateEcKeyPair)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/common/src/main/java/org/keycloak/common/util/KeyUtils.java:88 (KeyPairGenerator, method generateEcKeyPair). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M005: Key lifecycle: RSA

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/common/src/main/java/org/keycloak/common/util/KeyUtils.java:70 — RSA / KeyFactory; method: extractPublicKey
<pre>69:             RSAPublicKeySpec publicKeySpec = new RSAPublicKeySpec(rsaPrivateCrtKey.getModulus(), rsaPrivateCrtKey.getPublicExponent());
70:             KeyFactory keyFactory = KeyFactory.getInstance(&quot;RSA&quot;);
71:             return keyFactory.generatePublic(publicKeySpec);
72:         } catch (Exception e) {</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/common/src/main/java/org/keycloak/common/util/KeyUtils.java:70 (KeyFactory, method extractPublicKey)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/common/src/main/java/org/keycloak/common/util/KeyUtils.java:70 (KeyFactory, method extractPublicKey). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M006: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: Signature is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/core/src/main/java/org/keycloak/crypto/AsymmetricSignatureSignerContext.java:51 — &lt;dynamic&gt; / Signature; method: sign
<pre>50:         try {
51:             Signature signature = Signature.getInstance(JavaAlgorithm.getJavaAlgorithm(key.getAlgorithmOrDefault(), key.getCurve()));
52:             signature.initSign((PrivateKey) key.getPrivateKey());
53:             signature.update(data);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/core/src/main/java/org/keycloak/crypto/AsymmetricSignatureSignerContext.java:51 (Signature, method sign)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/core/src/main/java/org/keycloak/crypto/AsymmetricSignatureSignerContext.java:51 (Signature, method sign). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M007: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: Signature is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/core/src/main/java/org/keycloak/crypto/AsymmetricSignatureVerifierContext.java:60 — &lt;dynamic&gt; / Signature; method: getSignature
<pre>59:         try {
60:             return Signature.getInstance(JavaAlgorithm.getJavaAlgorithm(key.getAlgorithmOrDefault(), key.getCurve()));
61:         } catch (NoSuchAlgorithmException e) {
62:                                                                                 </pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/core/src/main/java/org/keycloak/crypto/AsymmetricSignatureVerifierContext.java:60 (Signature, method getSignature)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/core/src/main/java/org/keycloak/crypto/AsymmetricSignatureVerifierContext.java:60 (Signature, method getSignature). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M008: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: Mac is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/core/src/main/java/org/keycloak/crypto/MacSignatureSignerContext.java:47 — &lt;dynamic&gt; / Mac; method: sign
<pre>46:         try {
47:             Mac mac = Mac.getInstance(JavaAlgorithm.getJavaAlgorithm(key.getAlgorithmOrDefault()));
48:             mac.init(key.getSecretKey());
49:             mac.update(data);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/core/src/main/java/org/keycloak/crypto/MacSignatureSignerContext.java:47 (Mac, method sign)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/core/src/main/java/org/keycloak/crypto/MacSignatureSignerContext.java:47 (Mac, method sign). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M009: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: Mac is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/core/src/main/java/org/keycloak/crypto/MacSignatureVerifierContext.java:45 — &lt;dynamic&gt; / Mac; method: verify
<pre>44:         try {
45:             Mac mac = Mac.getInstance(JavaAlgorithm.getJavaAlgorithm(key.getAlgorithmOrDefault()));
46:             mac.init(key.getSecretKey());
47:             mac.update(data);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/core/src/main/java/org/keycloak/crypto/MacSignatureVerifierContext.java:45 (Mac, method verify)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/core/src/main/java/org/keycloak/crypto/MacSignatureVerifierContext.java:45 (Mac, method verify). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M010: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: Mac is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/core/src/main/java/org/keycloak/jose/jwe/enc/AesCbcHmacShaEncryptionProvider.java:150 — &lt;dynamic&gt; / Mac; method: computeAuthenticationTag
<pre>149:         String hmacShaAlg = getHmacShaAlgorithm();
150:         Mac macImpl = Mac.getInstance(hmacShaAlg);
151:         macImpl.init(hmacKeySpec);
152:         macImpl.update(concatenatedHmacInput);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/core/src/main/java/org/keycloak/jose/jwe/enc/AesCbcHmacShaEncryptionProvider.java:150 (Mac, method computeAuthenticationTag)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/core/src/main/java/org/keycloak/jose/jwe/enc/AesCbcHmacShaEncryptionProvider.java:150 (Mac, method computeAuthenticationTag). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M011: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: KeyFactory is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/core/src/main/java/org/keycloak/jose/jwk/AKPUtils.java:32 — &lt;dynamic&gt; / KeyFactory; method: fromEncodedPub
<pre>31:             EncodedKeySpec keySpec = new X509EncodedKeySpec(keyWithPadding);
32:             KeyFactory keyFactory = KeyFactory.getInstance(algorithm);
33: 
34:             return keyFactory.generatePublic(keySpec);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/core/src/main/java/org/keycloak/jose/jwk/AKPUtils.java:32 (KeyFactory, method fromEncodedPub)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/core/src/main/java/org/keycloak/jose/jwk/AKPUtils.java:32 (KeyFactory, method fromEncodedPub). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M012: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: KeyFactory is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/core/src/main/java/org/keycloak/jose/jwk/EdECUtilsImpl.java:108 — &lt;dynamic&gt; / KeyFactory; method: createOKPPublicKey
<pre>107:         try {
108:             publicKey = KeyFactory.getInstance(crv).generatePublic(keySpec);
109:         } catch (InvalidKeySpecException | NoSuchAlgorithmException e) {
110:             throw new RuntimeException(e);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/core/src/main/java/org/keycloak/jose/jwk/EdECUtilsImpl.java:108 (KeyFactory, method createOKPPublicKey)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/core/src/main/java/org/keycloak/jose/jwk/EdECUtilsImpl.java:108 (KeyFactory, method createOKPPublicKey). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M013: Key lifecycle: RSA

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/core/src/main/java/org/keycloak/jose/jwk/JWKParser.java:140 — RSA / KeyFactory; method: createRSAPublicKey
<pre>139:         try {
140:             KeyFactory kf = KeyFactory.getInstance(&quot;RSA&quot;);
141:             return kf.generatePublic(new RSAPublicKeySpec(modulus, publicExponent));
142:         } catch (Exception e) {</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/core/src/main/java/org/keycloak/jose/jwk/JWKParser.java:140 (KeyFactory, method createRSAPublicKey)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/core/src/main/java/org/keycloak/jose/jwk/JWKParser.java:140 (KeyFactory, method createRSAPublicKey). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M014: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: Mac is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/core/src/main/java/org/keycloak/jose/jws/crypto/HMACProvider.java:53 — &lt;dynamic&gt; / Mac; method: getMAC
<pre>52:         try {
53:             return Mac.getInstance(getJavaAlgorithm(alg));
54: 
55:         } catch (NoSuchAlgorithmException e) {</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/core/src/main/java/org/keycloak/jose/jws/crypto/HMACProvider.java:53 (Mac, method getMAC)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/core/src/main/java/org/keycloak/jose/jws/crypto/HMACProvider.java:53 (Mac, method getMAC). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M015: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: MessageDigest is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/core/src/main/java/org/keycloak/jose/jws/crypto/HashUtils.java:59 — &lt;dynamic&gt; / MessageDigest; method: hash
<pre>58:         try {
59:             MessageDigest md = MessageDigest.getInstance(javaAlgorithmName);
60:             md.update(inputBytes);
61:             return md.digest();</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/core/src/main/java/org/keycloak/jose/jws/crypto/HashUtils.java:59 (MessageDigest, method hash)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/core/src/main/java/org/keycloak/jose/jws/crypto/HashUtils.java:59 (MessageDigest, method hash). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M016: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: Signature is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/core/src/main/java/org/keycloak/jose/jws/crypto/RSAProvider.java:57 — &lt;dynamic&gt; / Signature; method: getSignature
<pre>56:         try {
57:             return Signature.getInstance(getJavaAlgorithm(alg));
58:         } catch (Exception e) {
59:             throw new RuntimeException(e);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/core/src/main/java/org/keycloak/jose/jws/crypto/RSAProvider.java:57 (Signature, method getSignature)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/core/src/main/java/org/keycloak/jose/jws/crypto/RSAProvider.java:57 (Signature, method getSignature). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M017: Key lifecycle: EC

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/BCECDSACryptoProvider.java:82 — EC / KeyFactory; method: getPublicFromPrivate
<pre>81:             ECPublicKeySpec publicKeySpec = new ECPublicKeySpec(q, bcecPrivateKey.getParameters());
82:             KeyFactory keyFactory = KeyFactory.getInstance(&quot;EC&quot;);
83:             return (ECPublicKey) keyFactory.generatePublic(publicKeySpec);
84: </pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/BCECDSACryptoProvider.java:82 (KeyFactory, method getPublicFromPrivate)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/BCECDSACryptoProvider.java:82 (KeyFactory, method getPublicFromPrivate). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M018: Key agreement: ECDH

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: high for API purpose; runtime use unverified. Evidence: KeyAgreement.getInstance establishes shared key material.
Replacement: Evaluate a supported ML-KEM-based or hybrid protocol; confirm protocol and provider support first.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/BCEcdhEsAlgorithmProvider.java:215 — ECDH / KeyAgreement; method: deriveSharedSecret
<pre>214:             throws NoSuchAlgorithmException, InvalidKeyException, IllegalStateException {
215:         KeyAgreement keyAgreement = KeyAgreement.getInstance(&quot;ECDH&quot;);
216:         keyAgreement.init(privateKey);
217:         keyAgreement.doPhase(publicKey, true);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/BCEcdhEsAlgorithmProvider.java:215 (KeyAgreement, method deriveSharedSecret)
- Redesign the evidenced key-agreement calls and peer handshake/KDF integration.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/BCEcdhEsAlgorithmProvider.java:215 (KeyAgreement, method deriveSharedSecret). Establish current behavior before changing these calls.
- Test two-peer shared-key establishment and authenticated negotiation, invalid encapsulations, downgrade rejection and interoperability.
- Regression-test session resumption, timeouts, key rotation, latency and rollback.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M019: Key lifecycle: EC

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/BCEcdhEsAlgorithmProvider.java:132 — EC / KeyPairGenerator; method: generateEcKeyPair
<pre>131:         try {
132:             KeyPairGenerator keyGen = KeyPairGenerator.getInstance(&quot;EC&quot;);
133:             SecureRandom randomGen = new SecureRandom();
134:             keyGen.initialize(params, randomGen);</pre>
- keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/BCEcdhEsAlgorithmProvider.java:206 — EC / KeyFactory; method: toPublicKey
<pre>205:             ECPublicKeySpec pubKeySpec = new ECPublicKeySpec(point, params);
206:             KeyFactory keyFactory = KeyFactory.getInstance(&quot;EC&quot;);
207:             return keyFactory.generatePublic(pubKeySpec);
208:         } catch (InvalidKeySpecException | NoSuchAlgorithmException e) {</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/BCEcdhEsAlgorithmProvider.java:132 (KeyPairGenerator, method generateEcKeyPair); keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/BCEcdhEsAlgorithmProvider.java:206 (KeyFactory, method toPublicKey)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/BCEcdhEsAlgorithmProvider.java:132 (KeyPairGenerator, method generateEcKeyPair); keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/BCEcdhEsAlgorithmProvider.java:206 (KeyFactory, method toPublicKey). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M020: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: KeyPairGenerator is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/DefaultCryptoProvider.java:131 — &lt;dynamic&gt; / KeyPairGenerator; method: getKeyPairGen
<pre>130:     public KeyPairGenerator getKeyPairGen(String algorithm) throws NoSuchAlgorithmException, NoSuchProviderException {
131:         return KeyPairGenerator.getInstance(algorithm, BouncyIntegration.PROVIDER);
132:     }
133: </pre>
- keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/DefaultCryptoProvider.java:137 — &lt;dynamic&gt; / KeyFactory; method: getKeyFactory
<pre>136:     public KeyFactory getKeyFactory(String algorithm) throws NoSuchAlgorithmException, NoSuchProviderException {
137:         return KeyFactory.getInstance(algorithm, BouncyIntegration.PROVIDER);
138:     }
139: </pre>
- keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/DefaultCryptoProvider.java:153 — &lt;dynamic&gt; / SecretKeyFactory; method: getSecretKeyFact
<pre>152:     public SecretKeyFactory getSecretKeyFact(String keyAlgorithm) throws NoSuchAlgorithmException, NoSuchProviderException {
153:         return SecretKeyFactory.getInstance(keyAlgorithm, BouncyIntegration.PROVIDER);
154:     }
155: </pre>
- keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/DefaultCryptoProvider.java:185 — &lt;dynamic&gt; / Signature; method: getSignature
<pre>184:     public Signature getSignature(String sigAlgName) throws NoSuchAlgorithmException, NoSuchProviderException {
185:         return Signature.getInstance(JavaAlgorithm.getJavaAlgorithm(sigAlgName), BouncyIntegration.PROVIDER);
186: 
187:     }</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/DefaultCryptoProvider.java:131 (KeyPairGenerator, method getKeyPairGen); keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/DefaultCryptoProvider.java:137 (KeyFactory, method getKeyFactory); keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/DefaultCryptoProvider.java:153 (SecretKeyFactory, method getSecretKeyFact); keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/DefaultCryptoProvider.java:185 (Signature, method getSignature)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/DefaultCryptoProvider.java:131 (KeyPairGenerator, method getKeyPairGen); keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/DefaultCryptoProvider.java:137 (KeyFactory, method getKeyFactory); keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/DefaultCryptoProvider.java:153 (SecretKeyFactory, method getSecretKeyFact); keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/DefaultCryptoProvider.java:185 (Signature, method getSignature). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M021: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: Cipher is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/DefaultRsaKeyEncryptionJWEAlgorithmProvider.java:36 — &lt;dynamic&gt; / Cipher; method: getCipherProvider
<pre>35:     private Cipher getCipherProvider() throws Exception {
36:         return Cipher.getInstance(jcaAlgorithmName);
37:     }
38: </pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/DefaultRsaKeyEncryptionJWEAlgorithmProvider.java:36 (Cipher, method getCipherProvider)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/crypto/default/src/main/java/org/keycloak/crypto/def/DefaultRsaKeyEncryptionJWEAlgorithmProvider.java:36 (Cipher, method getCipherProvider). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M022: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: Cipher is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/ElytronEcdhEsAlgorithmProvider.java:79 — &lt;dynamic&gt; / Cipher; method: decodeCek
<pre>78:         } else {
79:             Cipher cipher = Cipher.getInstance(getAesWrapAlgorithm(header.getAlgorithm()));
80:             cipher.init(Cipher.UNWRAP_MODE, new SecretKeySpec(derivedKey, &quot;[redacted]&quot;));
81:             return cipher.unwrap(encodedCek, &quot;[redacted]&quot;, Cipher.SECRET_KEY).getEncoded();</pre>
- keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/ElytronEcdhEsAlgorithmProvider.java:112 — &lt;dynamic&gt; / Cipher; method: encodeCek
<pre>111:         } else {
112:             Cipher cipher = Cipher.getInstance(getAesWrapAlgorithm(header.getAlgorithm()));
113:             cipher.init(Cipher.WRAP_MODE, new SecretKeySpec(derivedKey, &quot;[redacted]&quot;));
114:             byte[] cekBytes = keyStorage.getCekBytes();</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/ElytronEcdhEsAlgorithmProvider.java:79 (Cipher, method decodeCek); keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/ElytronEcdhEsAlgorithmProvider.java:112 (Cipher, method encodeCek)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/ElytronEcdhEsAlgorithmProvider.java:79 (Cipher, method decodeCek); keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/ElytronEcdhEsAlgorithmProvider.java:112 (Cipher, method encodeCek). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M023: Key agreement: ECDH

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: high for API purpose; runtime use unverified. Evidence: KeyAgreement.getInstance establishes shared key material.
Replacement: Evaluate a supported ML-KEM-based or hybrid protocol; confirm protocol and provider support first.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/ElytronEcdhEsAlgorithmProvider.java:183 — ECDH / KeyAgreement; method: deriveSharedSecret
<pre>182:             throws NoSuchAlgorithmException, InvalidKeyException, IllegalStateException {
183:         KeyAgreement keyAgreement = KeyAgreement.getInstance(&quot;ECDH&quot;);
184:         keyAgreement.init(privateKey);
185:         keyAgreement.doPhase(publicKey, true);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/ElytronEcdhEsAlgorithmProvider.java:183 (KeyAgreement, method deriveSharedSecret)
- Redesign the evidenced key-agreement calls and peer handshake/KDF integration.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/ElytronEcdhEsAlgorithmProvider.java:183 (KeyAgreement, method deriveSharedSecret). Establish current behavior before changing these calls.
- Test two-peer shared-key establishment and authenticated negotiation, invalid encapsulations, downgrade rejection and interoperability.
- Regression-test session resumption, timeouts, key rotation, latency and rollback.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M024: Key lifecycle: EC

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/ElytronEcdhEsAlgorithmProvider.java:125 — EC / KeyPairGenerator; method: generateEcKeyPair
<pre>124:         try {
125:             KeyPairGenerator keyGen = KeyPairGenerator.getInstance(&quot;EC&quot;);
126:             SecureRandom randomGen = SecureRandom.getInstance(&quot;[redacted]&quot;);
127:             keyGen.initialize(params, randomGen);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/ElytronEcdhEsAlgorithmProvider.java:125 (KeyPairGenerator, method generateEcKeyPair)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/ElytronEcdhEsAlgorithmProvider.java:125 (KeyPairGenerator, method generateEcKeyPair). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M025: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: Cipher is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/ElytronRsaKeyEncryptionJWEAlgorithmProvider.java:55 — &lt;dynamic&gt; / Cipher; method: getCipherProvider
<pre>54:     private Cipher getCipherProvider() throws Exception {
55:         return Cipher.getInstance(jcaAlgorithmName);
56:     }
57: </pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/ElytronRsaKeyEncryptionJWEAlgorithmProvider.java:55 (Cipher, method getCipherProvider)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/ElytronRsaKeyEncryptionJWEAlgorithmProvider.java:55 (Cipher, method getCipherProvider). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M026: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: KeyPairGenerator is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/WildFlyElytronProvider.java:128 — &lt;dynamic&gt; / KeyPairGenerator; method: getKeyPairGen
<pre>127:     public KeyPairGenerator getKeyPairGen(String algorithm) throws NoSuchAlgorithmException {
128:         return KeyPairGenerator.getInstance(algorithm);
129:     }
130: </pre>
- keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/WildFlyElytronProvider.java:138 — &lt;dynamic&gt; / KeyFactory; method: getKeyFactory
<pre>137:         }
138:         return KeyFactory.getInstance(algorithm);
139:     }
140: </pre>
- keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/WildFlyElytronProvider.java:153 — &lt;dynamic&gt; / SecretKeyFactory; method: getSecretKeyFact
<pre>152:     public SecretKeyFactory getSecretKeyFact(String keyAlgorithm) throws NoSuchAlgorithmException {
153:         return SecretKeyFactory.getInstance(keyAlgorithm);
154:     }
155: </pre>
- keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/WildFlyElytronProvider.java:200 — &lt;dynamic&gt; / Signature; method: getSignature
<pre>199:             default:
200:                 return Signature.getInstance(javaAlgorithm);
201:         }
202:     }</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/WildFlyElytronProvider.java:128 (KeyPairGenerator, method getKeyPairGen); keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/WildFlyElytronProvider.java:138 (KeyFactory, method getKeyFactory); keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/WildFlyElytronProvider.java:153 (SecretKeyFactory, method getSecretKeyFact); keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/WildFlyElytronProvider.java:200 (Signature, method getSignature)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/WildFlyElytronProvider.java:128 (KeyPairGenerator, method getKeyPairGen); keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/WildFlyElytronProvider.java:138 (KeyFactory, method getKeyFactory); keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/WildFlyElytronProvider.java:153 (SecretKeyFactory, method getSecretKeyFact); keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/WildFlyElytronProvider.java:200 (Signature, method getSignature). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M027: Signature: RSASSA-PSS

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: high for API purpose; runtime use unverified. Evidence: Signature.getInstance is a signing/verification API.
Replacement: Evaluate ML-DSA or SLH-DSA only where the signature protocol and all verifiers support it; no direct string substitution.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/WildFlyElytronProvider.java:184 — RSASSA-PSS / Signature; method: getSignature
<pre>183:             case JavaAlgorithm.PS256, JavaAlgorithm.PS384, JavaAlgorithm.PS512:
184:                 var signature = Signature.getInstance(&quot;RSASSA-PSS&quot;);
185: 
186:                 int digestLength = Integer.parseInt(javaAlgorithm.substring(3, 6));</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/WildFlyElytronProvider.java:184 (Signature, method getSignature)
- Update the evidenced signature creation/verification calls and their key-loading interfaces.
- Version signature encodings and coordinate signing and verifying consumers.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/crypto/elytron/src/main/java/org/keycloak/crypto/elytron/WildFlyElytronProvider.java:184 (Signature, method getSignature). Establish current behavior before changing these calls.
- Sign and verify representative payloads with the proposed provider; reject modified payloads, signatures and wrong keys.
- Test existing signature verification during transition, unsupported algorithm rejection, key rotation, payload sizes and latency.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M028: Key lifecycle: EC

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/BCFIPSECDSACryptoProvider.java:87 — EC / KeyFactory; method: getPublicFromPrivate
<pre>86: 
87:             KeyFactory keyFactory = KeyFactory.getInstance(&quot;EC&quot;);
88:             return (ECPublicKey) keyFactory.generatePublic(ecPublicKeySpec);
89:         } catch (NoSuchAlgorithmException e) {</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/BCFIPSECDSACryptoProvider.java:87 (KeyFactory, method getPublicFromPrivate)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/BCFIPSECDSACryptoProvider.java:87 (KeyFactory, method getPublicFromPrivate). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M029: Key lifecycle: EC

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/BCFIPSEcdhEsAlgorithmProvider.java:142 — EC / KeyPairGenerator; method: generateEcKeyPair
<pre>141:         try {
142:             KeyPairGenerator keyGen = KeyPairGenerator.getInstance(&quot;EC&quot;, &quot;[redacted]&quot;);
143:             SecureRandom randomGen = SecureRandom.getInstance(&quot;[redacted]&quot;, &quot;[redacted]&quot;);
144:             keyGen.initialize(params, randomGen);</pre>
- keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/BCFIPSEcdhEsAlgorithmProvider.java:212 — EC / KeyFactory; method: toPublicKey
<pre>211:             ECPublicKeySpec pubKeySpec = new ECPublicKeySpec(point, params);
212:             KeyFactory keyFactory = KeyFactory.getInstance(&quot;EC&quot;, &quot;[redacted]&quot;);
213:             return keyFactory.generatePublic(pubKeySpec);
214:         } catch (InvalidKeySpecException | NoSuchAlgorithmException | NoSuchProviderException e) {</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/BCFIPSEcdhEsAlgorithmProvider.java:142 (KeyPairGenerator, method generateEcKeyPair); keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/BCFIPSEcdhEsAlgorithmProvider.java:212 (KeyFactory, method toPublicKey)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/BCFIPSEcdhEsAlgorithmProvider.java:142 (KeyPairGenerator, method generateEcKeyPair); keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/BCFIPSEcdhEsAlgorithmProvider.java:212 (KeyFactory, method toPublicKey). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M030: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: KeyPairGenerator is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/FIPS1402Provider.java:198 — &lt;dynamic&gt; / KeyPairGenerator; method: getKeyPairGen
<pre>197:     public KeyPairGenerator getKeyPairGen(String algorithm) throws NoSuchAlgorithmException, NoSuchProviderException {
198:         return KeyPairGenerator.getInstance(algorithm, BouncyIntegration.PROVIDER);
199:     }
200: </pre>
- keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/FIPS1402Provider.java:203 — &lt;dynamic&gt; / KeyFactory; method: getKeyFactory
<pre>202:     public KeyFactory getKeyFactory(String algorithm) throws NoSuchAlgorithmException, NoSuchProviderException {
203:         return KeyFactory.getInstance(algorithm , BouncyIntegration.PROVIDER);
204:     }
205: </pre>
- keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/FIPS1402Provider.java:218 — &lt;dynamic&gt; / SecretKeyFactory; method: getSecretKeyFact
<pre>217:     public SecretKeyFactory getSecretKeyFact(String keyAlgorithm) throws NoSuchAlgorithmException, NoSuchProviderException {
218:         return SecretKeyFactory.getInstance(keyAlgorithm, BouncyIntegration.PROVIDER);
219:     }
220: </pre>
- keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/FIPS1402Provider.java:245 — &lt;dynamic&gt; / Signature; method: getSignature
<pre>244:     public Signature getSignature(String sigAlgName) throws NoSuchAlgorithmException, NoSuchProviderException {
245:         return Signature.getInstance(JavaAlgorithm.getJavaAlgorithm(sigAlgName), BouncyIntegration.PROVIDER);
246: 
247:     }</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/FIPS1402Provider.java:198 (KeyPairGenerator, method getKeyPairGen); keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/FIPS1402Provider.java:203 (KeyFactory, method getKeyFactory); keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/FIPS1402Provider.java:218 (SecretKeyFactory, method getSecretKeyFact); keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/FIPS1402Provider.java:245 (Signature, method getSignature)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/FIPS1402Provider.java:198 (KeyPairGenerator, method getKeyPairGen); keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/FIPS1402Provider.java:203 (KeyFactory, method getKeyFactory); keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/FIPS1402Provider.java:218 (SecretKeyFactory, method getSecretKeyFact); keycloak-main/crypto/fips1402/src/main/java/org/keycloak/crypto/fips/FIPS1402Provider.java:245 (Signature, method getSignature). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M031: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: MessageDigest is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/model/jpa/src/main/java/org/keycloak/storage/jpa/JpaHashUtils.java:44 — &lt;dynamic&gt; / MessageDigest; method: hash
<pre>43:         try {
44:             MessageDigest md = MessageDigest.getInstance(JavaAlgorithm.SHA512);
45:             md.update(inputBytes);
46:             return md.digest();</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/model/jpa/src/main/java/org/keycloak/storage/jpa/JpaHashUtils.java:44 (MessageDigest, method hash)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/model/jpa/src/main/java/org/keycloak/storage/jpa/JpaHashUtils.java:44 (MessageDigest, method hash). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M032: Key lifecycle: dsa

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/saml-core-api/src/main/java/org/keycloak/dom/xmlsec/w3/xmldsig/DSAKeyValueType.java:211 — dsa / KeyFactory; method: convertToPublicKey
<pre>210: 
211:             KeyFactory dsaKeyFactory = KeyFactory.getInstance(&quot;dsa&quot;);
212:             DSAPublicKeySpec kspec = new DSAPublicKeySpec(BigY, BigP, BigQ, BigG);
213:             return (DSAPublicKey) dsaKeyFactory.generatePublic(kspec);</pre>
- keycloak-main/saml-core-api/src/main/java/org/keycloak/dom/xmlsec/w3/xmldsig/DSAKeyValueType.java:234 — dsa / KeyFactory; method: convertToPrivateKey
<pre>233: 
234:             KeyFactory dsaKeyFactory = KeyFactory.getInstance(&quot;dsa&quot;);
235:             DSAPrivateKeySpec kspec = new DSAPrivateKeySpec(BigY, BigP, BigQ, BigG);
236:             return (DSAPrivateKey) dsaKeyFactory.generatePrivate(kspec);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/saml-core-api/src/main/java/org/keycloak/dom/xmlsec/w3/xmldsig/DSAKeyValueType.java:211 (KeyFactory, method convertToPublicKey); keycloak-main/saml-core-api/src/main/java/org/keycloak/dom/xmlsec/w3/xmldsig/DSAKeyValueType.java:234 (KeyFactory, method convertToPrivateKey)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/saml-core-api/src/main/java/org/keycloak/dom/xmlsec/w3/xmldsig/DSAKeyValueType.java:211 (KeyFactory, method convertToPublicKey); keycloak-main/saml-core-api/src/main/java/org/keycloak/dom/xmlsec/w3/xmldsig/DSAKeyValueType.java:234 (KeyFactory, method convertToPrivateKey). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M033: Key lifecycle: rsa

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/saml-core-api/src/main/java/org/keycloak/dom/xmlsec/w3/xmldsig/RSAKeyValueType.java:103 — rsa / KeyFactory; method: convertToPublicKey
<pre>102:             BigInteger bigEx = new BigInteger(1, massage(Base64.getMimeDecoder().decode(new String(exponent))));
103:             KeyFactory rsaKeyFactory = KeyFactory.getInstance(&quot;rsa&quot;);
104:             RSAPublicKeySpec kspec = new RSAPublicKeySpec(bigModulus, bigEx);
105:             return (RSAPublicKey) rsaKeyFactory.generatePublic(kspec);</pre>
- keycloak-main/saml-core-api/src/main/java/org/keycloak/dom/xmlsec/w3/xmldsig/RSAKeyValueType.java:122 — rsa / KeyFactory; method: convertToPrivateKey
<pre>121:             BigInteger bigEx = new BigInteger(1, massage(Base64.getMimeDecoder().decode(new String(exponent))));
122:             KeyFactory rsaKeyFactory = KeyFactory.getInstance(&quot;rsa&quot;);
123:             RSAPrivateKeySpec kspec = new RSAPrivateKeySpec(bigModulus, bigEx);
124:             return (RSAPrivateKey) rsaKeyFactory.generatePrivate(kspec);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/saml-core-api/src/main/java/org/keycloak/dom/xmlsec/w3/xmldsig/RSAKeyValueType.java:103 (KeyFactory, method convertToPublicKey); keycloak-main/saml-core-api/src/main/java/org/keycloak/dom/xmlsec/w3/xmldsig/RSAKeyValueType.java:122 (KeyFactory, method convertToPrivateKey)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/saml-core-api/src/main/java/org/keycloak/dom/xmlsec/w3/xmldsig/RSAKeyValueType.java:103 (KeyFactory, method convertToPublicKey); keycloak-main/saml-core-api/src/main/java/org/keycloak/dom/xmlsec/w3/xmldsig/RSAKeyValueType.java:122 (KeyFactory, method convertToPrivateKey). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M034: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: Signature is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/saml-core/src/main/java/org/keycloak/saml/SignatureAlgorithm.java:87 — &lt;dynamic&gt; / Signature; method: createSignature
<pre>86:         try {
87:             return Signature.getInstance(javaSignatureAlgorithm);
88:         } catch (Exception e) {
89:             throw new RuntimeException(e);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/saml-core/src/main/java/org/keycloak/saml/SignatureAlgorithm.java:87 (Signature, method createSignature)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/saml-core/src/main/java/org/keycloak/saml/SignatureAlgorithm.java:87 (Signature, method createSignature). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M035: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: Signature is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/saml-core/src/main/java/org/keycloak/saml/processing/core/saml/v2/util/SignatureUtil.java:212 — &lt;dynamic&gt; / Signature; method: getSignature
<pre>211:         if (&quot;[redacted]&quot;.equalsIgnoreCase(algo)) {
212:             sig = Signature.getInstance(PicketLinkFederationConstants.DSA_SIGNATURE_ALGORITHM);
213:         } else if (&quot;[redacted]&quot;.equalsIgnoreCase(algo)) {
214:             sig = Signature.getInstance(PicketLinkFederationConstants.RSA_SIGNATURE_ALGORITHM);</pre>
- keycloak-main/saml-core/src/main/java/org/keycloak/saml/processing/core/saml/v2/util/SignatureUtil.java:214 — &lt;dynamic&gt; / Signature; method: getSignature
<pre>213:         } else if (&quot;[redacted]&quot;.equalsIgnoreCase(algo)) {
214:             sig = Signature.getInstance(PicketLinkFederationConstants.RSA_SIGNATURE_ALGORITHM);
215:         } else
216:             throw logger.signatureUnknownAlgo(algo);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/saml-core/src/main/java/org/keycloak/saml/processing/core/saml/v2/util/SignatureUtil.java:212 (Signature, method getSignature); keycloak-main/saml-core/src/main/java/org/keycloak/saml/processing/core/saml/v2/util/SignatureUtil.java:214 (Signature, method getSignature)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/saml-core/src/main/java/org/keycloak/saml/processing/core/saml/v2/util/SignatureUtil.java:212 (Signature, method getSignature); keycloak-main/saml-core/src/main/java/org/keycloak/saml/processing/core/saml/v2/util/SignatureUtil.java:214 (Signature, method getSignature). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M036: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: MessageDigest is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/server-spi-private/src/main/java/org/keycloak/models/utils/SHAPasswordEncoder.java:60 — &lt;dynamic&gt; / MessageDigest; method: getMessageDigest
<pre>59:         try {
60:             return MessageDigest.getInstance(algorithm);
61:         } catch (NoSuchAlgorithmException e) {
62:             throw new RuntimeException(&quot;[redacted]&quot;);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/server-spi-private/src/main/java/org/keycloak/models/utils/SHAPasswordEncoder.java:60 (MessageDigest, method getMessageDigest)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/server-spi-private/src/main/java/org/keycloak/models/utils/SHAPasswordEncoder.java:60 (MessageDigest, method getMessageDigest). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M037: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: Mac is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/server-spi/src/main/java/org/keycloak/models/utils/HmacOTP.java:160 — &lt;dynamic&gt; / Mac; method: hmac_sha1
<pre>159:         try {
160:             Mac hmac = Mac.getInstance(crypto);
161:             SecretKeySpec macKey = new SecretKeySpec(keyBytes, &quot;[redacted]&quot;);
162: </pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/server-spi/src/main/java/org/keycloak/models/utils/HmacOTP.java:160 (Mac, method hmac_sha1)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/server-spi/src/main/java/org/keycloak/models/utils/HmacOTP.java:160 (Mac, method hmac_sha1). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M038: Key lifecycle: EC

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/services/src/main/java/org/keycloak/keys/AbstractGeneratedEcKeyProviderFactory.java:117 — EC / KeyFactory; method: getCurveFromPublicKey
<pre>116:         try {
117:             KeyFactory kf = KeyFactory.getInstance(&quot;EC&quot;);
118:             X509EncodedKeySpec publicKeySpec = new X509EncodedKeySpec(Base64.getMimeDecoder().decode(publicEcKeyBase64Encoded));
119:             ECPublicKey ecKey = (ECPublicKey) kf.generatePublic(publicKeySpec);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/services/src/main/java/org/keycloak/keys/AbstractGeneratedEcKeyProviderFactory.java:117 (KeyFactory, method getCurveFromPublicKey)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/services/src/main/java/org/keycloak/keys/AbstractGeneratedEcKeyProviderFactory.java:117 (KeyFactory, method getCurveFromPublicKey). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M039: Key lifecycle: EC

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedEcdhKeyProvider.java:58 — EC / KeyFactory; method: loadKey
<pre>57:             PKCS8EncodedKeySpec privateKeySpec = new PKCS8EncodedKeySpec(Base64.getMimeDecoder().decode(privateEcdhKeyBase64Encoded));
58:             KeyFactory kf = KeyFactory.getInstance(&quot;EC&quot;);
59:             PrivateKey decodedPrivateKey = kf.generatePrivate(privateKeySpec);
60: </pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedEcdhKeyProvider.java:58 (KeyFactory, method loadKey)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedEcdhKeyProvider.java:58 (KeyFactory, method loadKey). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M040: Key lifecycle: EC

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedEcdsaKeyProvider.java:58 — EC / KeyFactory; method: loadKey
<pre>57:             PKCS8EncodedKeySpec privateKeySpec = new PKCS8EncodedKeySpec(Base64.getMimeDecoder().decode(privateEcdsaKeyBase64Encoded));
58:             KeyFactory kf = KeyFactory.getInstance(&quot;EC&quot;);
59:             PrivateKey decodedPrivateKey = kf.generatePrivate(privateKeySpec);
60: </pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedEcdsaKeyProvider.java:58 (KeyFactory, method loadKey)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedEcdsaKeyProvider.java:58 (KeyFactory, method loadKey). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M041: Key lifecycle: EdDSA

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedEddsaKeyProvider.java:51 — EdDSA / KeyFactory; method: loadKey
<pre>50:             PKCS8EncodedKeySpec privateKeySpec = new PKCS8EncodedKeySpec(Base64.getMimeDecoder().decode(privateEddsaKeyBase64Encoded));
51:             KeyFactory kf = KeyFactory.getInstance(&quot;EdDSA&quot;);
52:             PrivateKey decodedPrivateKey = kf.generatePrivate(privateKeySpec);
53: </pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedEddsaKeyProvider.java:51 (KeyFactory, method loadKey)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedEddsaKeyProvider.java:51 (KeyFactory, method loadKey). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M042: Key lifecycle: EdDSA

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedEddsaKeyProviderFactory.java:135 — EdDSA / KeyFactory; method: getCurveFromPublicKey
<pre>134:         try {
135:             KeyFactory kf = KeyFactory.getInstance(&quot;EdDSA&quot;);
136:             X509EncodedKeySpec publicKeySpec = new X509EncodedKeySpec(Base64.getMimeDecoder().decode(publicEddsaKeyBase64Encoded));
137:             EdECPublicKey edEcKey = (EdECPublicKey) kf.generatePublic(publicKeySpec);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedEddsaKeyProviderFactory.java:135 (KeyFactory, method getCurveFromPublicKey)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedEddsaKeyProviderFactory.java:135 (KeyFactory, method getCurveFromPublicKey). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M043: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: KeyFactory is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedMlDsaKeyProvider.java:43 — &lt;dynamic&gt; / KeyFactory; method: loadKey
<pre>42:             PKCS8EncodedKeySpec privateKeySpec = new PKCS8EncodedKeySpec(Base64.getMimeDecoder().decode(privateMlDsaKeyBase64Encoded));
43:             KeyFactory kf = KeyFactory.getInstance(algorithm);
44:             PrivateKey decodedPrivateKey = kf.generatePrivate(privateKeySpec);
45: </pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedMlDsaKeyProvider.java:43 (KeyFactory, method loadKey)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedMlDsaKeyProvider.java:43 (KeyFactory, method loadKey). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M044: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: KeyPairGenerator is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedMlDsaKeyProviderFactory.java:131 — &lt;dynamic&gt; / KeyPairGenerator; method: generateKeys
<pre>130:         try {
131:             KeyPairGenerator keyGen = KeyPairGenerator.getInstance(algorithm);
132:             keyPair = keyGen.generateKeyPair();
133:             model.put(Attributes.PRIVATE_KEY_KEY, Base64.getEncoder().encodeToString(keyPair.getPrivate().getEncoded()));</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedMlDsaKeyProviderFactory.java:131 (KeyPairGenerator, method generateKeys)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/services/src/main/java/org/keycloak/keys/GeneratedMlDsaKeyProviderFactory.java:131 (KeyPairGenerator, method generateKeys). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M045: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: MessageDigest is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/services/src/main/java/org/keycloak/protocol/oidc/mappers/SHA256PairwiseSubMapper.java:90 — &lt;dynamic&gt; / MessageDigest; method: generateSub
<pre>89:         try {
90:             sha256 = MessageDigest.getInstance(HASH_ALGORITHM);
91:         } catch (NoSuchAlgorithmException e) {
92:             throw new IllegalStateException(e.getMessage(), e);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/services/src/main/java/org/keycloak/protocol/oidc/mappers/SHA256PairwiseSubMapper.java:90 (MessageDigest, method generateSub)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/services/src/main/java/org/keycloak/protocol/oidc/mappers/SHA256PairwiseSubMapper.java:90 (MessageDigest, method generateSub). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M046: Resolve algorithm: &lt;dynamic&gt;

Scope: application/config; deployment unverified. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: MessageDigest is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/services/src/main/java/org/keycloak/services/util/MtlsHoKTokenUtil.java:139 — &lt;dynamic&gt; / MessageDigest; method: getCertificateThumbprintInSHA256DERX509Base64UrlEncoded
<pre>138:         byte[] DERX509Hash = cert.getEncoded();
139:         MessageDigest md = MessageDigest.getInstance(DIGEST_ALG);
140:         md.update(DERX509Hash);
141:         String DERX509Base64UrlEncoded = Base64Url.encode(md.digest());</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/services/src/main/java/org/keycloak/services/util/MtlsHoKTokenUtil.java:139 (MessageDigest, method getCertificateThumbprintInSHA256DERX509Base64UrlEncoded)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm these calls execute in the deployed application before scheduling migration.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/services/src/main/java/org/keycloak/services/util/MtlsHoKTokenUtil.java:139 (MessageDigest, method getCertificateThumbprintInSHA256DERX509Base64UrlEncoded). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M047: Resolve algorithm: &lt;dynamic&gt;

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: Signature is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/authz/client/src/test/java/org/keycloak/authorization/client/test/ECDSAAlgorithmTest.java:50 — &lt;dynamic&gt; / Signature; method: test
<pre>49:         byte[] data = &quot;[redacted]&quot;.getBytes(StandardCharsets.UTF_8);
50:         Signature signature = Signature.getInstance(JavaAlgorithm.getJavaAlgorithm(algorithm.name()));
51:         signature.initSign(keyPair.getPrivate());
52:         signature.update(data);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/authz/client/src/test/java/org/keycloak/authorization/client/test/ECDSAAlgorithmTest.java:50 (Signature, method test)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/authz/client/src/test/java/org/keycloak/authorization/client/test/ECDSAAlgorithmTest.java:50 (Signature, method test). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M048: Key lifecycle: EC

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/authz/client/src/test/java/org/keycloak/authorization/client/test/ECDSAAlgorithmTest.java:43 — EC / KeyPairGenerator; method: ECDSAAlgorithmTest
<pre>42:     public ECDSAAlgorithmTest() throws Exception {
43:         keyPair = KeyPairGenerator.getInstance(&quot;EC&quot;).genKeyPair();
44:     }
45: </pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/authz/client/src/test/java/org/keycloak/authorization/client/test/ECDSAAlgorithmTest.java:43 (KeyPairGenerator, method ECDSAAlgorithmTest)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/authz/client/src/test/java/org/keycloak/authorization/client/test/ECDSAAlgorithmTest.java:43 (KeyPairGenerator, method ECDSAAlgorithmTest). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M049: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/core/src/test/java/org/keycloak/RSAVerifierTest.java:64 — RSA / KeyPairGenerator; method: setupCerts
<pre>63:                                                                       
64:         badPair = KeyPairGenerator.getInstance(&quot;RSA&quot;).generateKeyPair();
65:         idpPair = KeyPairGenerator.getInstance(&quot;[redacted]&quot;).generateKeyPair();
66:     }</pre>
- keycloak-main/core/src/test/java/org/keycloak/RSAVerifierTest.java:65 — RSA / KeyPairGenerator; method: setupCerts
<pre>64:         badPair = KeyPairGenerator.getInstance(&quot;[redacted]&quot;).generateKeyPair();
65:         idpPair = KeyPairGenerator.getInstance(&quot;RSA&quot;).generateKeyPair();
66:     }
67: </pre>
- keycloak-main/core/src/test/java/org/keycloak/RSAVerifierTest.java:91 — RSA / KeyPairGenerator; method: testVerificationWithAddedX5cAndJwk
<pre>90:     public void testVerificationWithAddedX5cAndJwk() throws Exception {
91:         KeyPair caKeyPair = KeyPairGenerator.getInstance(&quot;RSA&quot;).generateKeyPair();
92:         X509Certificate caCertificate = CertificateUtils.generateV1SelfSignedCertificate(caKeyPair, &quot;[redacted]&quot;);
93:         X509Certificate idpCertificate = CertificateUtils.generateV3Certificate(idpPair,</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/core/src/test/java/org/keycloak/RSAVerifierTest.java:64 (KeyPairGenerator, method setupCerts); keycloak-main/core/src/test/java/org/keycloak/RSAVerifierTest.java:65 (KeyPairGenerator, method setupCerts); keycloak-main/core/src/test/java/org/keycloak/RSAVerifierTest.java:91 (KeyPairGenerator, method testVerificationWithAddedX5cAndJwk)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/core/src/test/java/org/keycloak/RSAVerifierTest.java:64 (KeyPairGenerator, method setupCerts); keycloak-main/core/src/test/java/org/keycloak/RSAVerifierTest.java:65 (KeyPairGenerator, method setupCerts); keycloak-main/core/src/test/java/org/keycloak/RSAVerifierTest.java:91 (KeyPairGenerator, method testVerificationWithAddedX5cAndJwk). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M050: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/core/src/test/java/org/keycloak/SkeletonKeyTokenTest.java:62 — RSA / KeyPairGenerator; method: testRSA
<pre>61: 
62:         KeyPair keyPair = KeyPairGenerator.getInstance(&quot;RSA&quot;).generateKeyPair();
63: 
64:         String encoded = new JWSBuilder()</pre>
- keycloak-main/core/src/test/java/org/keycloak/SkeletonKeyTokenTest.java:82 — RSA / KeyPairGenerator; method: testSerialization
<pre>81: 
82:         KeyPair keyPair = KeyPairGenerator.getInstance(&quot;RSA&quot;).generateKeyPair();
83: 
84:         String encoded = new JWSBuilder()</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/core/src/test/java/org/keycloak/SkeletonKeyTokenTest.java:62 (KeyPairGenerator, method testRSA); keycloak-main/core/src/test/java/org/keycloak/SkeletonKeyTokenTest.java:82 (KeyPairGenerator, method testSerialization)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/core/src/test/java/org/keycloak/SkeletonKeyTokenTest.java:62 (KeyPairGenerator, method testRSA); keycloak-main/core/src/test/java/org/keycloak/SkeletonKeyTokenTest.java:82 (KeyPairGenerator, method testSerialization). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M051: Resolve algorithm: &lt;dynamic&gt;

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: KeyPairGenerator is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/core/src/test/java/org/keycloak/jose/jwk/AKPJWKTest.java:80 — &lt;dynamic&gt; / KeyPairGenerator; method: testPrefix
<pre>79:     private void testPrefix(String algorithm) throws NoSuchAlgorithmException {
80:         KeyPairGenerator kpg = KeyPairGenerator.getInstance(algorithm);
81: 
82:         byte[] expectedPrefix = kpg.generateKeyPair().getPublic().getEncoded();</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/core/src/test/java/org/keycloak/jose/jwk/AKPJWKTest.java:80 (KeyPairGenerator, method testPrefix)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/core/src/test/java/org/keycloak/jose/jwk/AKPJWKTest.java:80 (KeyPairGenerator, method testPrefix). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M052: Resolve algorithm: &lt;dynamic&gt;

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: Signature is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/core/src/test/java/org/keycloak/jose/jwk/JWKTest.java:285 — &lt;dynamic&gt; / Signature; method: sign
<pre>284:     private byte[] sign(byte[] data, String javaAlgorithm, PrivateKey key) throws Exception {
285:         Signature signature = Signature.getInstance(javaAlgorithm);
286:         signature.initSign(key);
287:         signature.update(data);</pre>
- keycloak-main/core/src/test/java/org/keycloak/jose/jwk/JWKTest.java:292 — &lt;dynamic&gt; / Signature; method: verify
<pre>291:     private boolean verify(byte[] data, byte[] signature, String javaAlgorithm, PublicKey key) throws Exception {
292:         Signature verifier = Signature.getInstance(javaAlgorithm);
293:         verifier.initVerify(key);
294:         verifier.update(data);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/core/src/test/java/org/keycloak/jose/jwk/JWKTest.java:285 (Signature, method sign); keycloak-main/core/src/test/java/org/keycloak/jose/jwk/JWKTest.java:292 (Signature, method verify)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/core/src/test/java/org/keycloak/jose/jwk/JWKTest.java:285 (Signature, method sign); keycloak-main/core/src/test/java/org/keycloak/jose/jwk/JWKTest.java:292 (Signature, method verify). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M053: Resolve algorithm: &lt;dynamic&gt;

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: Signature is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/core/src/test/java/org/keycloak/mdoc/MdocCredentialCreationAndSigningTest.java:201 — &lt;dynamic&gt; / Signature; method: assertIssuerAuthSignature
<pre>200: 
201:         Signature signature = Signature.getInstance(JavaAlgorithm.getJavaAlgorithm(Algorithm.ES256));
202:         signature.initVerify(publicKey);
203:         signature.update(sigStructure);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/core/src/test/java/org/keycloak/mdoc/MdocCredentialCreationAndSigningTest.java:201 (Signature, method assertIssuerAuthSignature)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/core/src/test/java/org/keycloak/mdoc/MdocCredentialCreationAndSigningTest.java:201 (Signature, method assertIssuerAuthSignature). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M054: Key lifecycle: EC

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/core/src/test/java/org/keycloak/sdjwt/TestSettings.java:166 — EC / KeyFactory; method: readEcdsaPublic
<pre>165:         try {
166:             KeyFactory keyFactory = KeyFactory.getInstance(&quot;EC&quot;);
167: 
168:                                     </pre>
- keycloak-main/core/src/test/java/org/keycloak/sdjwt/TestSettings.java:192 — EC / KeyFactory; method: readEcdsaKeyPair
<pre>191:         try {
192:             KeyFactory keyFactory = KeyFactory.getInstance(&quot;EC&quot;);
193: 
194:                                     </pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/core/src/test/java/org/keycloak/sdjwt/TestSettings.java:166 (KeyFactory, method readEcdsaPublic); keycloak-main/core/src/test/java/org/keycloak/sdjwt/TestSettings.java:192 (KeyFactory, method readEcdsaKeyPair)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/core/src/test/java/org/keycloak/sdjwt/TestSettings.java:166 (KeyFactory, method readEcdsaPublic); keycloak-main/core/src/test/java/org/keycloak/sdjwt/TestSettings.java:192 (KeyFactory, method readEcdsaKeyPair). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M055: Key lifecycle: EC

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/crypto/default/src/test/java/org/keycloak/crypto/def/test/BCEcdhEsAlgorithmProviderTest.java:147 — EC / KeyFactory; method: getPublicKey
<pre>146:         ECPublicKeySpec pubKeySpec = new ECPublicKeySpec(point, params);
147:         KeyFactory keyFactory = KeyFactory.getInstance(&quot;EC&quot;);
148:         return keyFactory.generatePublic(pubKeySpec);
149:     }</pre>
- keycloak-main/crypto/default/src/test/java/org/keycloak/crypto/def/test/BCEcdhEsAlgorithmProviderTest.java:158 — EC / KeyFactory; method: getPrivateKey
<pre>157:         ECPrivateKeySpec privKeySpec = new ECPrivateKeySpec(d, params);
158:         KeyFactory keyFactory = KeyFactory.getInstance(&quot;EC&quot;);
159:         return keyFactory.generatePrivate(privKeySpec);
160:     }</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/crypto/default/src/test/java/org/keycloak/crypto/def/test/BCEcdhEsAlgorithmProviderTest.java:147 (KeyFactory, method getPublicKey); keycloak-main/crypto/default/src/test/java/org/keycloak/crypto/def/test/BCEcdhEsAlgorithmProviderTest.java:158 (KeyFactory, method getPrivateKey)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/crypto/default/src/test/java/org/keycloak/crypto/def/test/BCEcdhEsAlgorithmProviderTest.java:147 (KeyFactory, method getPublicKey); keycloak-main/crypto/default/src/test/java/org/keycloak/crypto/def/test/BCEcdhEsAlgorithmProviderTest.java:158 (KeyFactory, method getPrivateKey). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M056: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/CRLDistributionPointTest.java:124 — RSA / KeyPairGenerator; method: createCRLcert
<pre>123:         }
124:         KeyPair keyPair = KeyPairGenerator.getInstance(&quot;RSA&quot;).genKeyPair();
125:         X509CertificateBuilder cbuilder = new X509CertificateBuilder()
126:         .setSubjectDn(dn)</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/CRLDistributionPointTest.java:124 (KeyPairGenerator, method createCRLcert)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/CRLDistributionPointTest.java:124 (KeyPairGenerator, method createCRLcert). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M057: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/ElytronCertificateUtilsProviderTest.java:75 — RSA / KeyPairGenerator; method: generateRsaKeyPair
<pre>74:     private static KeyPair generateRsaKeyPair() throws Exception {
75:         KeyPairGenerator generator = KeyPairGenerator.getInstance(&quot;RSA&quot;);
76:         generator.initialize(2048);
77:         return generator.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/ElytronCertificateUtilsProviderTest.java:75 (KeyPairGenerator, method generateRsaKeyPair)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/ElytronCertificateUtilsProviderTest.java:75 (KeyPairGenerator, method generateRsaKeyPair). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M058: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/ElytronOCSPPoviderTest.java:62 — RSA / KeyPairGenerator; method: createCert
<pre>61:         
62:         KeyPair keyPair = KeyPairGenerator.getInstance(&quot;RSA&quot;).genKeyPair();
63:         List&lt;AccessDescription&gt; accessDescriptions = new ArrayList&lt;&gt;();
64:         String accessMethodId = &quot;[redacted]&quot;;</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/ElytronOCSPPoviderTest.java:62 (KeyPairGenerator, method createCert)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/ElytronOCSPPoviderTest.java:62 (KeyPairGenerator, method createCert). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M059: Key lifecycle: RSASSA-PSS

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/ElytronSignatureAlgTest.java:28 — RSASSA-PSS / KeyPairGenerator; method: signatureDefaultAlg
<pre>27:     public void signatureDefaultAlg() throws NoSuchAlgorithmException, InvalidKeyException, SignatureException, InvalidAlgorithmParameterException, InvalidKeySpecException {
28:         KeyPair keyPair = KeyPairGenerator.getInstance(&quot;RSASSA-PSS&quot;).genKeyPair();
29:         KeyWrapper key = new KeyWrapper();
30:                                                       </pre>
- keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/ElytronSignatureAlgTest.java:34 — RSASSA-PSS / KeyFactory; method: signatureDefaultAlg
<pre>33:         KeySpec kspec = new PKCS8EncodedKeySpec(keyPair.getPrivate().getEncoded());
34:         key.setPrivateKey(KeyFactory.getInstance(&quot;RSASSA-PSS&quot;).generatePrivate(kspec));
35:             
36:         Signature signature = Signature.getInstance(&quot;[redacted]&quot;);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/ElytronSignatureAlgTest.java:28 (KeyPairGenerator, method signatureDefaultAlg); keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/ElytronSignatureAlgTest.java:34 (KeyFactory, method signatureDefaultAlg)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/ElytronSignatureAlgTest.java:28 (KeyPairGenerator, method signatureDefaultAlg); keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/ElytronSignatureAlgTest.java:34 (KeyFactory, method signatureDefaultAlg). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M060: Signature: RSASSA-PSS

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: high for API purpose; runtime use unverified. Evidence: Signature.getInstance is a signing/verification API.
Replacement: Evaluate ML-DSA or SLH-DSA only where the signature protocol and all verifiers support it; no direct string substitution.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/ElytronSignatureAlgTest.java:36 — RSASSA-PSS / Signature; method: signatureDefaultAlg
<pre>35:             
36:         Signature signature = Signature.getInstance(&quot;RSASSA-PSS&quot;);
37:         MGF1ParameterSpec ps = MGF1ParameterSpec.SHA256;
38:         AlgorithmParameterSpec params = new PSSParameterSpec(ps.getDigestAlgorithm(), &quot;[redacted]&quot;, ps, 32, 1);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/ElytronSignatureAlgTest.java:36 (Signature, method signatureDefaultAlg)
- Update the evidenced signature creation/verification calls and their key-loading interfaces.
- Version signature encodings and coordinate signing and verifying consumers.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/crypto/elytron/src/test/java/org/keycloak/crypto/elytron/test/ElytronSignatureAlgTest.java:36 (Signature, method signatureDefaultAlg). Establish current behavior before changing these calls.
- Sign and verify representative payloads with the proposed provider; reject modified payloads, signatures and wrong keys.
- Test existing signature verification during transition, unsupported algorithm rejection, key rotation, payload sizes and latency.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M061: Key lifecycle: EC

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/crypto/fips1402/src/test/java/org/keycloak/crypto/fips/test/BCFIPSEcdhEsAlgorithmProviderTest.java:135 — EC / KeyFactory; method: getPublicKey
<pre>134:         ECPublicKeySpec pubKeySpec = new ECPublicKeySpec(point, params);
135:         KeyFactory keyFactory = KeyFactory.getInstance(&quot;EC&quot;, &quot;[redacted]&quot;);
136:         return keyFactory.generatePublic(pubKeySpec);
137:     }</pre>
- keycloak-main/crypto/fips1402/src/test/java/org/keycloak/crypto/fips/test/BCFIPSEcdhEsAlgorithmProviderTest.java:146 — EC / KeyFactory; method: getPrivateKey
<pre>145:         ECPrivateKeySpec privKeySpec = new ECPrivateKeySpec(d, params);
146:         KeyFactory keyFactory = KeyFactory.getInstance(&quot;EC&quot;, &quot;[redacted]&quot;);
147:         return keyFactory.generatePrivate(privKeySpec);
148:     }</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/crypto/fips1402/src/test/java/org/keycloak/crypto/fips/test/BCFIPSEcdhEsAlgorithmProviderTest.java:135 (KeyFactory, method getPublicKey); keycloak-main/crypto/fips1402/src/test/java/org/keycloak/crypto/fips/test/BCFIPSEcdhEsAlgorithmProviderTest.java:146 (KeyFactory, method getPrivateKey)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/crypto/fips1402/src/test/java/org/keycloak/crypto/fips/test/BCFIPSEcdhEsAlgorithmProviderTest.java:135 (KeyFactory, method getPublicKey); keycloak-main/crypto/fips1402/src/test/java/org/keycloak/crypto/fips/test/BCFIPSEcdhEsAlgorithmProviderTest.java:146 (KeyFactory, method getPrivateKey). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M062: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/saml-core/src/test/java/org/keycloak/saml/processing/api/saml/v2/sig/SAML2SignatureTest.java:46 — RSA / KeyPairGenerator; method: generateKeys
<pre>45:     public static void generateKeys() throws Exception {
46:         KeyPairGenerator gen = KeyPairGenerator.getInstance(&quot;RSA&quot;);
47:         gen.initialize(2048);
48:         keyPair = gen.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/saml-core/src/test/java/org/keycloak/saml/processing/api/saml/v2/sig/SAML2SignatureTest.java:46 (KeyPairGenerator, method generateKeys)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/saml-core/src/test/java/org/keycloak/saml/processing/api/saml/v2/sig/SAML2SignatureTest.java:46 (KeyPairGenerator, method generateKeys). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M063: Resolve algorithm: &lt;dynamic&gt;

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: Signature is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/services/src/test/java/org/keycloak/jose/jwk/ServerJWKTest.java:112 — &lt;dynamic&gt; / Signature; method: sign
<pre>111:     private byte[] sign(byte[] data, String javaAlgorithm, PrivateKey key) throws Exception {
112:         Signature signature = Signature.getInstance(javaAlgorithm);
113:         signature.initSign(key);
114:         signature.update(data);</pre>
- keycloak-main/services/src/test/java/org/keycloak/jose/jwk/ServerJWKTest.java:119 — &lt;dynamic&gt; / Signature; method: verify
<pre>118:     private boolean verify(byte[] data, byte[] signature, String javaAlgorithm, PublicKey key) throws Exception {
119:         Signature verifier = Signature.getInstance(javaAlgorithm);
120:         verifier.initVerify(key);
121:         verifier.update(data);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/services/src/test/java/org/keycloak/jose/jwk/ServerJWKTest.java:112 (Signature, method sign); keycloak-main/services/src/test/java/org/keycloak/jose/jwk/ServerJWKTest.java:119 (Signature, method verify)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/services/src/test/java/org/keycloak/jose/jwk/ServerJWKTest.java:112 (Signature, method sign); keycloak-main/services/src/test/java/org/keycloak/jose/jwk/ServerJWKTest.java:119 (Signature, method verify). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M064: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/services/src/test/java/org/keycloak/procotol/docker/installation/DockerKeyIdentifierTest.java:27 — RSA / KeyPairGenerator; method: shouldBlah
<pre>26:     public void shouldBlah() throws Exception {
27:         final KeyPairGenerator keyGen = KeyPairGenerator.getInstance(&quot;RSA&quot;);
28:         keyGen.initialize(2048, new SecureRandom());
29: </pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/services/src/test/java/org/keycloak/procotol/docker/installation/DockerKeyIdentifierTest.java:27 (KeyPairGenerator, method shouldBlah)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/services/src/test/java/org/keycloak/procotol/docker/installation/DockerKeyIdentifierTest.java:27 (KeyPairGenerator, method shouldBlah). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M065: Key lifecycle: EC

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/services/src/test/java/org/keycloak/protocol/oid4vc/issuance/credentialbuilder/MdocCredentialBuilderTest.java:100 — EC / KeyPairGenerator; method: shouldAcceptProofKeyWithoutAlgorithm
<pre>99:     public void shouldAcceptProofKeyWithoutAlgorithm() throws Exception {
100:         KeyPairGenerator keyPairGenerator = KeyPairGenerator.getInstance(&quot;EC&quot;);
101:         keyPairGenerator.initialize(new ECGenParameterSpec(&quot;[redacted]&quot;));
102:         KeyPair issuerKeyPair = keyPairGenerator.generateKeyPair();</pre>
- keycloak-main/services/src/test/java/org/keycloak/protocol/oid4vc/issuance/credentialbuilder/MdocCredentialBuilderTest.java:124 — EC / KeyPairGenerator; method: shouldSignMdocCredentialWithEcIssuerKey
<pre>123:     public void shouldSignMdocCredentialWithEcIssuerKey() throws Exception {
124:         KeyPairGenerator keyPairGenerator = KeyPairGenerator.getInstance(&quot;EC&quot;);
125:         keyPairGenerator.initialize(new ECGenParameterSpec(&quot;[redacted]&quot;));
126:         KeyPair issuerKeyPair = keyPairGenerator.generateKeyPair();</pre>
- keycloak-main/services/src/test/java/org/keycloak/protocol/oid4vc/issuance/credentialbuilder/MdocCredentialBuilderTest.java:150 — EC / KeyPairGenerator; method: shouldProduceParseableIssuerSignedStructure
<pre>149:     public void shouldProduceParseableIssuerSignedStructure() throws Exception {
150:         KeyPairGenerator keyPairGenerator = KeyPairGenerator.getInstance(&quot;EC&quot;);
151:         keyPairGenerator.initialize(new ECGenParameterSpec(&quot;[redacted]&quot;));
152:         KeyPair issuerKeyPair = keyPairGenerator.generateKeyPair();</pre>
- keycloak-main/services/src/test/java/org/keycloak/protocol/oid4vc/issuance/credentialbuilder/MdocCredentialBuilderTest.java:292 — EC / KeyPairGenerator; method: generateEcKeyPair
<pre>291:     private static KeyPair generateEcKeyPair() throws Exception {
292:         KeyPairGenerator keyPairGenerator = KeyPairGenerator.getInstance(&quot;EC&quot;);
293:         keyPairGenerator.initialize(new ECGenParameterSpec(&quot;[redacted]&quot;));
294:         return keyPairGenerator.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/services/src/test/java/org/keycloak/protocol/oid4vc/issuance/credentialbuilder/MdocCredentialBuilderTest.java:100 (KeyPairGenerator, method shouldAcceptProofKeyWithoutAlgorithm); keycloak-main/services/src/test/java/org/keycloak/protocol/oid4vc/issuance/credentialbuilder/MdocCredentialBuilderTest.java:124 (KeyPairGenerator, method shouldSignMdocCredentialWithEcIssuerKey); keycloak-main/services/src/test/java/org/keycloak/protocol/oid4vc/issuance/credentialbuilder/MdocCredentialBuilderTest.java:150 (KeyPairGenerator, method shouldProduceParseableIssuerSignedStructure); keycloak-main/services/src/test/java/org/keycloak/protocol/oid4vc/issuance/credentialbuilder/MdocCredentialBuilderTest.java:292 (KeyPairGenerator, method generateEcKeyPair)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/services/src/test/java/org/keycloak/protocol/oid4vc/issuance/credentialbuilder/MdocCredentialBuilderTest.java:100 (KeyPairGenerator, method shouldAcceptProofKeyWithoutAlgorithm); keycloak-main/services/src/test/java/org/keycloak/protocol/oid4vc/issuance/credentialbuilder/MdocCredentialBuilderTest.java:124 (KeyPairGenerator, method shouldSignMdocCredentialWithEcIssuerKey); keycloak-main/services/src/test/java/org/keycloak/protocol/oid4vc/issuance/credentialbuilder/MdocCredentialBuilderTest.java:150 (KeyPairGenerator, method shouldProduceParseableIssuerSignedStructure); keycloak-main/services/src/test/java/org/keycloak/protocol/oid4vc/issuance/credentialbuilder/MdocCredentialBuilderTest.java:292 (KeyPairGenerator, method generateEcKeyPair). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M066: Rsa encryption or wrapping: RSA/ECB/OAEPPadding

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: medium; operation mode needs confirmation. Evidence: Cipher requests RSA; encrypt/decrypt/wrap role must be checked.
Replacement: Evaluate an envelope redesign using supported ML-KEM key establishment and authenticated symmetric encryption; ML-KEM does not directly encrypt data.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/services/src/test/java/org/keycloak/protocol/saml/SamlEncryptionTest.java:91 — RSA/ECB/OAEPPadding / Cipher; method: beforeClass
<pre>90:                                                                           
91:             cipher = Cipher.getInstance(&quot;RSA/ECB/OAEPPadding&quot;);
92:         } catch (NoSuchAlgorithmException|NoSuchPaddingException e) {
93:                      </pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/services/src/test/java/org/keycloak/protocol/saml/SamlEncryptionTest.java:91 (Cipher, method beforeClass)
- Inspect encrypt/decrypt/wrap mode at the evidenced Cipher calls.
- Version ciphertext/envelope formats and adapt key wrapping/unwrapping consumers.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/services/src/test/java/org/keycloak/protocol/saml/SamlEncryptionTest.java:91 (Cipher, method beforeClass). Establish current behavior before changing these calls.
- Round-trip representative payload sizes; reject altered ciphertext, invalid keys and invalid encapsulations.
- Test legacy ciphertext recovery, format-version handling, key rotation and rollback without data loss.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M067: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/services/src/test/java/org/keycloak/protocol/saml/SamlEncryptionTest.java:67 — RSA / KeyPairGenerator; method: Needs confirmation
<pre>66:         try {
67:             KeyPairGenerator rsa = KeyPairGenerator.getInstance(&quot;RSA&quot;);
68:             rsa.initialize(2048);
69:             rsaKeyPair = rsa.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/services/src/test/java/org/keycloak/protocol/saml/SamlEncryptionTest.java:67 (KeyPairGenerator, method Needs confirmation)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/services/src/test/java/org/keycloak/protocol/saml/SamlEncryptionTest.java:67 (KeyPairGenerator, method Needs confirmation). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M068: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/services/src/test/java/org/keycloak/protocol/saml/SamlProtocolTest.java:76 — RSA / KeyPairGenerator; method: Needs confirmation
<pre>75:         try {
76:             KeyPairGenerator rsa = KeyPairGenerator.getInstance(&quot;RSA&quot;);
77:             rsa.initialize(2048);
78:             rsaKeyPair = rsa.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/services/src/test/java/org/keycloak/protocol/saml/SamlProtocolTest.java:76 (KeyPairGenerator, method Needs confirmation)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/services/src/test/java/org/keycloak/protocol/saml/SamlProtocolTest.java:76 (KeyPairGenerator, method Needs confirmation). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M069: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/services/src/test/java/org/keycloak/protocol/saml/SamlProtocolUtilsTest.java:61 — RSA / KeyPairGenerator; method: Needs confirmation
<pre>60:         try {
61:             KeyPairGenerator rsa = KeyPairGenerator.getInstance(&quot;RSA&quot;);
62:             rsa.initialize(2048);
63:             rsaKeyPair = rsa.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/services/src/test/java/org/keycloak/protocol/saml/SamlProtocolUtilsTest.java:61 (KeyPairGenerator, method Needs confirmation)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/services/src/test/java/org/keycloak/protocol/saml/SamlProtocolUtilsTest.java:61 (KeyPairGenerator, method Needs confirmation). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M070: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/tests/base/src/test/java/org/keycloak/tests/broker/trust/TrustMaterialIdentityProviderTest.java:321 — RSA / KeyPairGenerator; method: createRsaKeyPair
<pre>320:     private static KeyPair createRsaKeyPair() throws Exception {
321:         KeyPairGenerator generator = KeyPairGenerator.getInstance(&quot;RSA&quot;);
322:         generator.initialize(2048);
323:         return generator.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/tests/base/src/test/java/org/keycloak/tests/broker/trust/TrustMaterialIdentityProviderTest.java:321 (KeyPairGenerator, method createRsaKeyPair)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/tests/base/src/test/java/org/keycloak/tests/broker/trust/TrustMaterialIdentityProviderTest.java:321 (KeyPairGenerator, method createRsaKeyPair). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M071: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/tests/base/src/test/java/org/keycloak/tests/client/OIDCJwksClientRegistrationTest.java:189 — RSA / KeyPairGenerator; method: testTwoClientsWithSameKid
<pre>188:                                                 
189:         KeyPairGenerator generator = KeyPairGenerator.getInstance(&quot;RSA&quot;);
190:         generator.initialize(2048);
191:         PublicKey client2PublicKey = generator.generateKeyPair().getPublic();</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/tests/base/src/test/java/org/keycloak/tests/client/OIDCJwksClientRegistrationTest.java:189 (KeyPairGenerator, method testTwoClientsWithSameKid)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/tests/base/src/test/java/org/keycloak/tests/client/OIDCJwksClientRegistrationTest.java:189 (KeyPairGenerator, method testTwoClientsWithSameKid). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M072: Key lifecycle: EC

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/tests/base/src/test/java/org/keycloak/tests/keys/GeneratedEcdhKeyProviderTest.java:311 — EC / KeyFactory; method: getCurveFromPublicKey
<pre>310:     private String getCurveFromPublicKey(String publicEcKeyBase64Encoded) throws Exception {
311:         KeyFactory kf = KeyFactory.getInstance(&quot;EC&quot;);
312:         X509EncodedKeySpec publicKeySpec = new X509EncodedKeySpec(Base64.getMimeDecoder().decode(publicEcKeyBase64Encoded));
313:         ECPublicKey ecKey = (ECPublicKey) kf.generatePublic(publicKeySpec);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/tests/base/src/test/java/org/keycloak/tests/keys/GeneratedEcdhKeyProviderTest.java:311 (KeyFactory, method getCurveFromPublicKey)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/tests/base/src/test/java/org/keycloak/tests/keys/GeneratedEcdhKeyProviderTest.java:311 (KeyFactory, method getCurveFromPublicKey). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M073: Key lifecycle: EC

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/tests/base/src/test/java/org/keycloak/tests/keys/GeneratedEcdsaKeyProviderTest.java:239 — EC / KeyFactory; method: getCurveFromPublicKey
<pre>238:     private String getCurveFromPublicKey(String publicEcdsaKeyBase64Encoded) throws Exception {
239:         KeyFactory kf = KeyFactory.getInstance(&quot;EC&quot;);
240:         X509EncodedKeySpec publicKeySpec = new X509EncodedKeySpec(Base64.getMimeDecoder().decode(publicEcdsaKeyBase64Encoded));
241:         ECPublicKey ecKey = (ECPublicKey) kf.generatePublic(publicKeySpec);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/tests/base/src/test/java/org/keycloak/tests/keys/GeneratedEcdsaKeyProviderTest.java:239 (KeyFactory, method getCurveFromPublicKey)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/tests/base/src/test/java/org/keycloak/tests/keys/GeneratedEcdsaKeyProviderTest.java:239 (KeyFactory, method getCurveFromPublicKey). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M074: Key lifecycle: EC

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/tests/base/src/test/java/org/keycloak/tests/model/CredentialConcurrencyTest.java:161 — EC / KeyPairGenerator; method: webAuthnCounterUpdatesPreserveValidatedSnapshot
<pre>160:     public void webAuthnCounterUpdatesPreserveValidatedSnapshot(KeycloakSession session) throws Exception {
161:         KeyPairGenerator generator = KeyPairGenerator.getInstance(&quot;EC&quot;);
162:         generator.initialize(new ECGenParameterSpec(&quot;[redacted]&quot;));
163:         KeyPair keyPair = generator.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/tests/base/src/test/java/org/keycloak/tests/model/CredentialConcurrencyTest.java:161 (KeyPairGenerator, method webAuthnCounterUpdatesPreserveValidatedSnapshot)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/tests/base/src/test/java/org/keycloak/tests/model/CredentialConcurrencyTest.java:161 (KeyPairGenerator, method webAuthnCounterUpdatesPreserveValidatedSnapshot). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M075: Signature: SHA256withECDSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: high for API purpose; runtime use unverified. Evidence: Signature.getInstance is a signing/verification API.
Replacement: Evaluate ML-DSA or SLH-DSA only where the signature protocol and all verifiers support it; no direct string substitution.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/tests/base/src/test/java/org/keycloak/tests/model/CredentialConcurrencyTest.java:287 — SHA256withECDSA / Signature; method: webAuthnInput
<pre>286:                 .put(digest.digest(&quot;[redacted]&quot;.getBytes(UTF_8))).put((byte) 1).putInt(counter).array();
287:         Signature signature = Signature.getInstance(&quot;SHA256withECDSA&quot;);
288:         signature.initSign(keyPair.getPrivate());
289:         signature.update(authenticatorData);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/tests/base/src/test/java/org/keycloak/tests/model/CredentialConcurrencyTest.java:287 (Signature, method webAuthnInput)
- Update the evidenced signature creation/verification calls and their key-loading interfaces.
- Version signature encodings and coordinate signing and verifying consumers.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/tests/base/src/test/java/org/keycloak/tests/model/CredentialConcurrencyTest.java:287 (Signature, method webAuthnInput). Establish current behavior before changing these calls.
- Sign and verify representative payloads with the proposed provider; reject modified payloads, signatures and wrong keys.
- Test existing signature verification during transition, unsupported algorithm rejection, key rotation, payload sizes and latency.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M076: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/tests/base/src/test/java/org/keycloak/tests/oauth/RefreshTokenTest.java:536 — RSA / KeyPairGenerator; method: refreshTokenRejectedAfterEnablingCNFCheck
<pre>535:                                                                                                             
536:         KeyPair rsaKeyPair = KeyPairGenerator.getInstance(&quot;RSA&quot;).generateKeyPair();
537:         String dpopProof = DPoPGenerator.generateRsaSignedDPoPProof(rsaKeyPair, &quot;[redacted]&quot;, oauth.getEndpoints().getToken(), null);
538: </pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/tests/base/src/test/java/org/keycloak/tests/oauth/RefreshTokenTest.java:536 (KeyPairGenerator, method refreshTokenRejectedAfterEnablingCNFCheck)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/tests/base/src/test/java/org/keycloak/tests/oauth/RefreshTokenTest.java:536 (KeyPairGenerator, method refreshTokenRejectedAfterEnablingCNFCheck). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M077: Key lifecycle: EC

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/MdocTestSigningKey.java:60 — EC / KeyPairGenerator; method: Needs confirmation
<pre>59:         try {
60:             KeyPairGenerator keyGenerator = KeyPairGenerator.getInstance(&quot;EC&quot;);
61:             keyGenerator.initialize(new ECGenParameterSpec(&quot;[redacted]&quot;));
62:             KeyPair caKeyPair = keyGenerator.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/MdocTestSigningKey.java:60 (KeyPairGenerator, method Needs confirmation)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/MdocTestSigningKey.java:60 (KeyPairGenerator, method Needs confirmation). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M078: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/OID4VCIssuerEndpointEncryptionTest.java:379 — RSA / KeyPairGenerator; method: Needs confirmation
<pre>378:     private static Map&lt;String, Object&gt; generateRsaJwkWithPrivateKey() throws NoSuchAlgorithmException {
379:         var keyGen = java.security.KeyPairGenerator.getInstance(&quot;RSA&quot;);
380:         keyGen.initialize(2048);
381:         var keyPair = keyGen.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/OID4VCIssuerEndpointEncryptionTest.java:379 (KeyPairGenerator, method Needs confirmation)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/OID4VCIssuerEndpointEncryptionTest.java:379 (KeyPairGenerator, method Needs confirmation). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M079: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/OID4VCIssuerTestBase.java:410 — RSA / KeyPairGenerator; method: getRsaKey
<pre>409:         try {
410:             KeyPairGenerator kpg = KeyPairGenerator.getInstance(&quot;RSA&quot;);
411:             kpg.initialize(2048);
412:             var keyPair = kpg.generateKeyPair();</pre>
- keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/OID4VCIssuerTestBase.java:674 — RSA / KeyPairGenerator; method: createRsaKeyProviderComponentWithNonSelfSignedLeaf
<pre>673:         try {
674:             KeyPairGenerator kpg = KeyPairGenerator.getInstance(&quot;RSA&quot;);
675:             kpg.initialize(2048);
676:             KeyPair caKeyPair = kpg.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/OID4VCIssuerTestBase.java:410 (KeyPairGenerator, method getRsaKey); keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/OID4VCIssuerTestBase.java:674 (KeyPairGenerator, method createRsaKeyProviderComponentWithNonSelfSignedLeaf)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/OID4VCIssuerTestBase.java:410 (KeyPairGenerator, method getRsaKey); keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/OID4VCIssuerTestBase.java:674 (KeyPairGenerator, method createRsaKeyProviderComponentWithNonSelfSignedLeaf). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M080: Key lifecycle: EC

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/OID4VCProofTestUtils.java:144 — EC / KeyPairGenerator; method: createEcKeyPair
<pre>143:         try {
144:             KeyPairGenerator kpg = KeyPairGenerator.getInstance(&quot;EC&quot;, BouncyIntegration.PROVIDER);
145:             kpg.initialize(256);
146:             var keyPair = kpg.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/OID4VCProofTestUtils.java:144 (KeyPairGenerator, method createEcKeyPair)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/OID4VCProofTestUtils.java:144 (KeyPairGenerator, method createEcKeyPair). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M081: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/OID4VCProofTestUtils.java:163 — RSA / KeyPairGenerator; method: createRsaKeyPair
<pre>162:         try {
163:             KeyPairGenerator kpg = KeyPairGenerator.getInstance(&quot;RSA&quot;, BouncyIntegration.PROVIDER);
164:             kpg.initialize(2048);
165:             var keyPair = kpg.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/OID4VCProofTestUtils.java:163 (KeyPairGenerator, method createRsaKeyPair)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/OID4VCProofTestUtils.java:163 (KeyPairGenerator, method createRsaKeyPair). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M082: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/abca/OIDCAttestationBasedClientAuthenticationTest.java:226 — RSA / KeyPairGenerator; method: testClientAttestationWithKidAndX5cFallsBackToKidWithoutX509TrustAnchors
<pre>225:                                                                                                     
226:         KeyPairGenerator kpg = KeyPairGenerator.getInstance(&quot;RSA&quot;);
227:         kpg.initialize(2048);
228: </pre>
- keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/abca/OIDCAttestationBasedClientAuthenticationTest.java:241 — RSA / KeyPairGenerator; method: runX5cAttestationTest
<pre>240:     private void runX5cAttestationTest(String trustedCaName, String signingCaName, boolean expectSuccess) throws Exception {
241:         KeyPairGenerator kpg = KeyPairGenerator.getInstance(&quot;RSA&quot;);
242:         kpg.initialize(2048);
243: </pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/abca/OIDCAttestationBasedClientAuthenticationTest.java:226 (KeyPairGenerator, method testClientAttestationWithKidAndX5cFallsBackToKidWithoutX509TrustAnchors); keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/abca/OIDCAttestationBasedClientAuthenticationTest.java:241 (KeyPairGenerator, method runX5cAttestationTest)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/abca/OIDCAttestationBasedClientAuthenticationTest.java:226 (KeyPairGenerator, method testClientAttestationWithKidAndX5cFallsBackToKidWithoutX509TrustAnchors); keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/abca/OIDCAttestationBasedClientAuthenticationTest.java:241 (KeyPairGenerator, method runX5cAttestationTest). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M083: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/credentialbuilder/CredentialBuilderTest.java:41 — RSA / KeyPairGenerator; method: createRsaKey
<pre>40:         try {
41:             var kpg = java.security.KeyPairGenerator.getInstance(&quot;RSA&quot;);
42:             kpg.initialize(2048);
43:             var kp = kpg.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/credentialbuilder/CredentialBuilderTest.java:41 (KeyPairGenerator, method createRsaKey)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/credentialbuilder/CredentialBuilderTest.java:41 (KeyPairGenerator, method createRsaKey). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M084: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/credentialbuilder/JwtCredentialBuilderTest.java:125 — RSA / KeyPairGenerator; method: shouldBindHolderKeyWithCnfClaim
<pre>124:                                             
125:         var holderKeyPair = KeyPairGenerator.getInstance(&quot;RSA&quot;).generateKeyPair();
126:         JWK holderJwk = JWKBuilder.create().kid(&quot;[redacted]&quot;).rs256(holderKeyPair.getPublic());
127:         jwtCredentialBody.addKeyBinding(holderJwk);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/credentialbuilder/JwtCredentialBuilderTest.java:125 (KeyPairGenerator, method shouldBindHolderKeyWithCnfClaim)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/credentialbuilder/JwtCredentialBuilderTest.java:125 (KeyPairGenerator, method shouldBindHolderKeyWithCnfClaim). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M085: Key lifecycle: EC

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/credentialbuilder/SdJwtCredentialBuilderTest.java:202 — EC / KeyPairGenerator; method: shouldBindHolderKeyWithCnfClaim
<pre>201: 
202:         var holderKeyPair = KeyPairGenerator.getInstance(&quot;EC&quot;).generateKeyPair();
203:         JWK holderJwk = JWKBuilder.create().kid(&quot;[redacted]&quot;).ec(holderKeyPair.getPublic());
204:         sdJwtCredentialBody.addKeyBinding(holderJwk);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/credentialbuilder/SdJwtCredentialBuilderTest.java:202 (KeyPairGenerator, method shouldBindHolderKeyWithCnfClaim)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/credentialbuilder/SdJwtCredentialBuilderTest.java:202 (KeyPairGenerator, method shouldBindHolderKeyWithCnfClaim). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M086: Key lifecycle: EC

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/signing/OID4VCKeyAttestationTest.java:159 — EC / KeyPairGenerator; method: create
<pre>158: 
159:                 KeyPairGenerator keyGen = KeyPairGenerator.getInstance(&quot;EC&quot;);
160:                 keyGen.initialize(new ECGenParameterSpec(&quot;[redacted]&quot;));
161:                 KeyPair caKeyPair = keyGen.generateKeyPair();</pre>
- keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/signing/OID4VCKeyAttestationTest.java:1354 — EC / KeyPairGenerator; method: runValidSelfSignedX5cJwtProofWithoutAttestationTest
<pre>1353:         try {
1354:             KeyPairGenerator keyGen = KeyPairGenerator.getInstance(&quot;EC&quot;);
1355:             keyGen.initialize(new ECGenParameterSpec(&quot;[redacted]&quot;));
1356:             KeyPair keyPair = keyGen.generateKeyPair();</pre>
- keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/signing/OID4VCKeyAttestationTest.java:1605 — EC / KeyPairGenerator; method: runAttestationWithSelfSignedX5cCertificateChainIsRejected
<pre>1604:         try {
1605:             KeyPairGenerator keyGen = KeyPairGenerator.getInstance(&quot;EC&quot;);
1606:             keyGen.initialize(new ECGenParameterSpec(&quot;[redacted]&quot;));
1607:             KeyPair keyPair = keyGen.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/signing/OID4VCKeyAttestationTest.java:159 (KeyPairGenerator, method create); keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/signing/OID4VCKeyAttestationTest.java:1354 (KeyPairGenerator, method runValidSelfSignedX5cJwtProofWithoutAttestationTest); keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/signing/OID4VCKeyAttestationTest.java:1605 (KeyPairGenerator, method runAttestationWithSelfSignedX5cCertificateChainIsRejected)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/signing/OID4VCKeyAttestationTest.java:159 (KeyPairGenerator, method create); keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/signing/OID4VCKeyAttestationTest.java:1354 (KeyPairGenerator, method runValidSelfSignedX5cJwtProofWithoutAttestationTest); keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/signing/OID4VCKeyAttestationTest.java:1605 (KeyPairGenerator, method runAttestationWithSelfSignedX5cCertificateChainIsRejected). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M087: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/signing/SdJwtCredentialSignerTest.java:450 — RSA / KeyPairGenerator; method: ensureHaipCompliantCertificateChain
<pre>449:         try {
450:             KeyPairGenerator kpg = KeyPairGenerator.getInstance(&quot;RSA&quot;);
451:             kpg.initialize(2048);
452:             KeyPair caKeyPair = kpg.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/signing/SdJwtCredentialSignerTest.java:450 (KeyPairGenerator, method ensureHaipCompliantCertificateChain)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/issuance/signing/SdJwtCredentialSignerTest.java:450 (KeyPairGenerator, method ensureHaipCompliantCertificateChain). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M088: Key lifecycle: EC

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/presentation/OID4VPTrustMaterialDelegationTest.java:333 — EC / KeyPairGenerator; method: create
<pre>332: 
333:                 KeyPairGenerator keyGen = KeyPairGenerator.getInstance(&quot;EC&quot;);
334:                 keyGen.initialize(new ECGenParameterSpec(&quot;[redacted]&quot;));
335:                 KeyPair caKeyPair = keyGen.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/presentation/OID4VPTrustMaterialDelegationTest.java:333 (KeyPairGenerator, method create)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/presentation/OID4VPTrustMaterialDelegationTest.java:333 (KeyPairGenerator, method create). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M089: Resolve algorithm: &lt;dynamic&gt;

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: KeyPairGenerator is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/presentation/OID4VPVerifierTestBase.java:123 — &lt;dynamic&gt; / KeyPairGenerator; method: addVerifierSigningKey
<pre>122:         try {
123:             KeyPairGenerator kpg = KeyPairGenerator.getInstance(KeyType.EC);
124:             ECGenParameterSpec ecSpec = new ECGenParameterSpec(CryptoConstants.EC_KEY_SECP256R1);
125:             kpg.initialize(ecSpec);</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/presentation/OID4VPVerifierTestBase.java:123 (KeyPairGenerator, method addVerifierSigningKey)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/tests/base/src/test/java/org/keycloak/tests/oid4vc/presentation/OID4VPVerifierTestBase.java:123 (KeyPairGenerator, method addVerifierSigningKey). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M090: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/tests/base/src/test/java/org/keycloak/tests/saml/AbstractSamlTest.java:70 — RSA / KeyFactory; method: initCrypto
<pre>69:         CryptoIntegration.init(this.getClass().getClassLoader());
70:         KeyFactory kfRsa = KeyFactory.getInstance(&quot;RSA&quot;);
71:         samlClientSalesPostSigPrivateKeyPk = kfRsa.generatePrivate(new PKCS8EncodedKeySpec(Base64.getDecoder().decode(SAML_CLIENT_SALES_POST_SIG_PRIVATE_KEY)));
72:         samlClientSalesPostSigPublicKeyPk = kfRsa.generatePublic(new X509EncodedKeySpec(Base64.getDecoder().decode(SAML_CLIENT_SALES_POST_SIG_PUBLIC_KEY)));</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/tests/base/src/test/java/org/keycloak/tests/saml/AbstractSamlTest.java:70 (KeyFactory, method initCrypto)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/tests/base/src/test/java/org/keycloak/tests/saml/AbstractSamlTest.java:70 (KeyFactory, method initCrypto). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M091: Key lifecycle: EC

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/tests/conformance/src/test/java/org/keycloak/tests/conformance/ConformanceSigningKey.java:129 — EC / KeyPairGenerator; method: generate
<pre>128:             }
129:             KeyPairGenerator keyGenerator = KeyPairGenerator.getInstance(&quot;EC&quot;);
130:             keyGenerator.initialize(new ECGenParameterSpec(&quot;[redacted]&quot;));
131:             KeyPair caKeyPair = keyGenerator.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/tests/conformance/src/test/java/org/keycloak/tests/conformance/ConformanceSigningKey.java:129 (KeyPairGenerator, method generate)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/tests/conformance/src/test/java/org/keycloak/tests/conformance/ConformanceSigningKey.java:129 (KeyPairGenerator, method generate). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M092: Key lifecycle: EC

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/tests/conformance/src/test/java/org/keycloak/tests/conformance/vci/VciTestSigningKey.java:87 — EC / KeyPairGenerator; method: Needs confirmation
<pre>86: 
87:             KeyPairGenerator keyGenerator = KeyPairGenerator.getInstance(&quot;EC&quot;);
88:             keyGenerator.initialize(new ECGenParameterSpec(&quot;[redacted]&quot;));
89:             KeyPair caKeyPair = keyGenerator.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/tests/conformance/src/test/java/org/keycloak/tests/conformance/vci/VciTestSigningKey.java:87 (KeyPairGenerator, method Needs confirmation)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/tests/conformance/src/test/java/org/keycloak/tests/conformance/vci/VciTestSigningKey.java:87 (KeyPairGenerator, method Needs confirmation). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M093: Resolve algorithm: &lt;dynamic&gt;

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: KeyGenerator is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/tests/utils/src/main/java/org/keycloak/tests/utils/KeyUtils.java:71 — &lt;dynamic&gt; / KeyGenerator; method: generateSecretKey
<pre>70:     public static SecretKey generateSecretKey(String algorithm, int keySize) throws NoSuchAlgorithmException, NoSuchProviderException {
71:         KeyGenerator keyGen = KeyGenerator.getInstance(JavaAlgorithm.getJavaAlgorithm(algorithm), BouncyIntegration.PROVIDER);
72:         keyGen.init(keySize);
73:         return keyGen.generateKey();</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/tests/utils/src/main/java/org/keycloak/tests/utils/KeyUtils.java:71 (KeyGenerator, method generateSecretKey)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/tests/utils/src/main/java/org/keycloak/tests/utils/KeyUtils.java:71 (KeyGenerator, method generateSecretKey). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M094: Resolve algorithm: &lt;dynamic&gt;

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: KeyGenerator is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/testsuite/integration-arquillian/tests/base/src/main/java/org/keycloak/testsuite/util/KeyUtils.java:71 — &lt;dynamic&gt; / KeyGenerator; method: generateSecretKey
<pre>70:     public static SecretKey generateSecretKey(String algorithm, int keySize) throws NoSuchAlgorithmException, NoSuchProviderException {
71:         KeyGenerator keyGen = KeyGenerator.getInstance(JavaAlgorithm.getJavaAlgorithm(algorithm), BouncyIntegration.PROVIDER);
72:         keyGen.init(keySize);
73:         return keyGen.generateKey();</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/testsuite/integration-arquillian/tests/base/src/main/java/org/keycloak/testsuite/util/KeyUtils.java:71 (KeyGenerator, method generateSecretKey)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/testsuite/integration-arquillian/tests/base/src/main/java/org/keycloak/testsuite/util/KeyUtils.java:71 (KeyGenerator, method generateSecretKey). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M095: Resolve algorithm: &lt;dynamic&gt;

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: MessageDigest is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/testsuite/integration-arquillian/tests/base/src/main/java/org/keycloak/testsuite/util/MutualTLSUtils.java:143 — &lt;dynamic&gt; / MessageDigest; method: getThumbprintFromClientCert
<pre>142:         try {
143:             MessageDigest md = MessageDigest.getInstance(digestAlg);
144:             md.update(DERX509Hash);
145:             DERX509Base64UrlEncoded = Base64Url.encode(md.digest());</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/testsuite/integration-arquillian/tests/base/src/main/java/org/keycloak/testsuite/util/MutualTLSUtils.java:143 (MessageDigest, method getThumbprintFromClientCert)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/testsuite/integration-arquillian/tests/base/src/main/java/org/keycloak/testsuite/util/MutualTLSUtils.java:143 (MessageDigest, method getThumbprintFromClientCert). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M096: Resolve algorithm: &lt;dynamic&gt;

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: KeyFactory is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/testsuite/integration-arquillian/tests/base/src/main/java/org/keycloak/testsuite/util/TokenSignatureUtil.java:180 — &lt;dynamic&gt; / KeyFactory; method: getRealmPublicKey
<pre>179:                 try {
180:                     kf = KeyFactory.getInstance(rep.getType());
181:                 } catch (NoSuchAlgorithmException e) {
182:                     e.printStackTrace();</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/testsuite/integration-arquillian/tests/base/src/main/java/org/keycloak/testsuite/util/TokenSignatureUtil.java:180 (KeyFactory, method getRealmPublicKey)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/testsuite/integration-arquillian/tests/base/src/main/java/org/keycloak/testsuite/util/TokenSignatureUtil.java:180 (KeyFactory, method getRealmPublicKey). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M097: Resolve algorithm: &lt;dynamic&gt;

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: SecretKeyFactory is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/testsuite/integration-arquillian/tests/base/src/test/java/org/keycloak/testsuite/forms/PasswordHashingTest.java:382 — &lt;dynamic&gt; / SecretKeyFactory; method: assertEncoded
<pre>381:             KeySpec spec = new PBEKeySpec(password.toCharArray(), salt, iterations, keyLength);
382:             byte[] key = SecretKeyFactory.getInstance(algorithm).generateSecret(spec).getEncoded();
383:             if (expectedSuccess) {
384:                 assertEquals(Base64.getEncoder().encodeToString(key), credential.getPasswordSecretData().getValue());</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/testsuite/integration-arquillian/tests/base/src/test/java/org/keycloak/testsuite/forms/PasswordHashingTest.java:382 (SecretKeyFactory, method assertEncoded)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/testsuite/integration-arquillian/tests/base/src/test/java/org/keycloak/testsuite/forms/PasswordHashingTest.java:382 (SecretKeyFactory, method assertEncoded). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M098: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyFactory creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/testsuite/integration-arquillian/tests/base/src/test/java/org/keycloak/testsuite/saml/AbstractSamlTest.java:89 — RSA / KeyFactory; method: Needs confirmation
<pre>88:             CryptoIntegration.init(Thread.currentThread().getContextClassLoader());
89:             KeyFactory kfRsa = KeyFactory.getInstance(&quot;RSA&quot;);
90:             SAML_CLIENT_SALES_POST_SIG_PRIVATE_KEY_PK = kfRsa.generatePrivate(new PKCS8EncodedKeySpec(Base64.getDecoder().decode(SAML_CLIENT_SALES_POST_SIG_PRIVATE_KEY)));
91:             SAML_CLIENT_SALES_POST_SIG_PUBLIC_KEY_PK = kfRsa.generatePublic(new X509EncodedKeySpec(Base64.getDecoder().decode(SAML_CLIENT_SALES_POST_SIG_PUBLIC_KEY)));</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/testsuite/integration-arquillian/tests/base/src/test/java/org/keycloak/testsuite/saml/AbstractSamlTest.java:89 (KeyFactory, method Needs confirmation)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/testsuite/integration-arquillian/tests/base/src/test/java/org/keycloak/testsuite/saml/AbstractSamlTest.java:89 (KeyFactory, method Needs confirmation). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M099: Resolve algorithm: &lt;dynamic&gt;

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low; API known, algorithm unresolved. Evidence: Signature is detected, but its algorithm/provider must be resolved before selecting a migration.
Replacement: Needs confirmation — resolve the algorithm/provider before choosing a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/testsuite/integration-arquillian/tests/base/src/test/java/org/keycloak/testsuite/util/LogoutTokenUtil.java:46 — &lt;dynamic&gt; / Signature; method: generateSignedLogoutToken
<pre>45:         try {
46:             Signature signature = Signature.getInstance(JavaAlgorithm.RS256);
47:             signature.initSign(privateKey);
48:             String data = logoutTokenHeaderEncoded + &quot;[redacted]&quot; + logoutTokenPayloadEncoded;</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/testsuite/integration-arquillian/tests/base/src/test/java/org/keycloak/testsuite/util/LogoutTokenUtil.java:46 (Signature, method generateSignedLogoutToken)
- Trace the algorithm expression and runtime configuration at each evidenced call.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/testsuite/integration-arquillian/tests/base/src/test/java/org/keycloak/testsuite/util/LogoutTokenUtil.java:46 (Signature, method generateSignedLogoutToken). Establish current behavior before changing these calls.
- Exercise each supported configuration and record selected algorithms/providers.
- Test missing, unsupported and malformed algorithm configuration.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.

## M100: Key lifecycle: RSA

Scope: test. QES: Needs confirmation. Date: Needs confirmation.
Purpose confidence: low for final key purpose. Evidence: KeyPairGenerator creates or loads keys; signing versus key establishment is not established.
Replacement: Needs confirmation — establish the key’s signing or key-establishment role before selecting a replacement.
Prerequisites: Needs confirmation. Wave: 1. Needs confirmation — no proven prerequisites; no relative priority implied

- keycloak-main/testsuite/integration-arquillian/tests/base/src/test/java/org/keycloak/testsuite/util/RealmManager.java:82 — RSA / KeyPairGenerator; method: generateKeys
<pre>81:         try {
82:             KeyPairGenerator generator = KeyPairGenerator.getInstance(&quot;RSA&quot;);
83:             generator.initialize(2048);
84:             keyPair = generator.generateKeyPair();</pre>

### Components to change

- Review and adapt these evidenced components: keycloak-main/testsuite/integration-arquillian/tests/base/src/test/java/org/keycloak/testsuite/util/RealmManager.java:82 (KeyPairGenerator, method generateKeys)
- Trace consumers of the evidenced key generation/loading calls.
- After purpose confirmation, plan compatible generation, import/export, storage and rotation.

### Compatibility checks

- Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.
- Confirm deployed provider/library version, supported parameters and peer compatibility.
- Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.

### Validation and regression tests

- Add regression coverage for keycloak-main/testsuite/integration-arquillian/tests/base/src/test/java/org/keycloak/testsuite/util/RealmManager.java:82 (KeyPairGenerator, method generateKeys). Establish current behavior before changing these calls.
- Test key generation/import/export and error handling with the chosen provider after role confirmation.
- Regression-test every confirmed key consumer and historical data/signatures.

Needs confirmation — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.


## Replacement decisions

Application modified/encrypted: **No — assessment only**.

- F0001: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0002: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0003: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0004: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0005: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0006: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0007: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0008: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0009: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0010: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0011: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0012: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0013: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0014: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0015: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0016: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0017: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0018: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0019: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0020: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0021: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0022: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0023: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0024: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0025: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0026: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0027: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0028: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0029: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0030: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0031: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0032: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0033: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0034: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0035: **PQ replacement candidate**. Supported ML-KEM-based key establishment. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0036: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0037: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0038: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0039: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0040: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0041: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0042: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0043: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0044: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0045: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0046: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0047: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0048: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0049: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0050: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0051: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0052: **PQ replacement candidate**. Supported ML-KEM-based key establishment. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0053: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0054: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0055: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0056: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0057: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0058: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0059: **PQ replacement candidate**. ML-DSA / SLH-DSA signatures. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0060: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0061: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0062: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0063: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0064: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0065: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0066: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0067: **PQ replacement candidate**. ML-DSA / SLH-DSA signatures. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0068: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0069: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0070: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0071: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0072: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0073: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0074: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0075: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0076: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0077: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0078: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0079: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0080: **Modernize existing cryptography**. Purpose-appropriate modern hash or authenticated encryption. This is a classical security review, separate from PQ migration. Confirm how the primitive is used before choosing its replacement.
- F0081: **Modernize existing cryptography**. Purpose-appropriate modern hash or authenticated encryption. This is a classical security review, separate from PQ migration. Confirm how the primitive is used before choosing its replacement.
- F0082: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0083: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0084: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0085: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0086: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0087: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0088: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0089: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0090: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0091: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0092: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0093: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0094: **Modernize existing cryptography**. Purpose-appropriate modern hash or authenticated encryption. This is a classical security review, separate from PQ migration. Confirm how the primitive is used before choosing its replacement.
- F0095: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0096: **Modernize existing cryptography**. Purpose-appropriate modern hash or authenticated encryption. This is a classical security review, separate from PQ migration. Confirm how the primitive is used before choosing its replacement.
- F0097: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0098: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0099: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0100: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0101: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0102: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0103: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0104: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0105: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0106: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0107: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0108: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0109: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0110: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0111: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0112: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0113: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0114: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0115: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0116: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0117: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0118: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0119: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0120: **PQ replacement candidate**. Redesign: ML-KEM key establishment + authenticated data encryption. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0121: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0122: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0123: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0124: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0125: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0126: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0127: **PQC reference — verify use**. Verify provider, parameters and interoperability. A PQC name in source is not proof of an active, correctly configured post-quantum implementation.
- F0128: **PQC reference — verify use**. Verify provider, parameters and interoperability. A PQC name in source is not proof of an active, correctly configured post-quantum implementation.
- F0129: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0130: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0131: **PQ replacement candidate**. ML-DSA / SLH-DSA signatures. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0132: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0133: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0134: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0135: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0136: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0137: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0138: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0139: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0140: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0141: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0142: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0143: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0144: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0145: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0146: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0147: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0148: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0149: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0150: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0151: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0152: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0153: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0154: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0155: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0156: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0157: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0158: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0159: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0160: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0161: **Modernize existing cryptography**. Purpose-appropriate modern hash or authenticated encryption. This is a classical security review, separate from PQ migration. Confirm how the primitive is used before choosing its replacement.
- F0162: **Modernize existing cryptography**. Purpose-appropriate modern hash or authenticated encryption. This is a classical security review, separate from PQ migration. Confirm how the primitive is used before choosing its replacement.
- F0163: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0164: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
