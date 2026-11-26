# Application cryptography assessment

Archive: keycloak/keycloak@refs/heads/main.zip
SHA-256: 245d28c80392f55dd54ba9faab12a094f3e7abfe37158ac2da75ca7da3966613

Verdict: **REVIEW_REQUIRED**

Future quantum crackability: **UNKNOWN from this source scan.** This report does not say that the application can or cannot be cracked. A source-name match is not proof of live use, and no match is not proof of safety.

Scanned 9731 supported files (8750 Java files). Found 164 source occurrences.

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

Skipped files: 3867; reasons and per-finding recommendations are in assessment.json.

References: [NIST ML-KEM](https://csrc.nist.gov/pubs/fips/203/final), [NIST ML-DSA](https://csrc.nist.gov/pubs/fips/204/final).
