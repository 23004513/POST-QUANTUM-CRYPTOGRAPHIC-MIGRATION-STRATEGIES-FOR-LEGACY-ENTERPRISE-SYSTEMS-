# Application cryptography assessment

Archive: spring-security-main.zip
SHA-256: 324966395d850cb4bf7c0524571d32b600af59f5280b5959657897b7cb5e4526

Verdict: **REVIEW_REQUIRED**

Future quantum crackability: **UNKNOWN from this source scan.** This report does not say that the application can or cannot be cracked. A source-name match is not proof of live use, and no match is not proof of safety.

Scanned 5016 supported files (4449 Java files). Found 144 source occurrences.

## Findings

| ID | Location | Context | API / algorithm | Review category |
|---|---|---|---|---|
| F0001 | spring-security-main/config/src/integration-test/java/org/springframework/security/config/annotation/authentication/ldap/LdapAuthenticationProviderBuilderSecurityBuilderTests.java:305 | application/config; deployment unverified | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0002 | spring-security-main/config/src/integration-test/java/org/springframework/security/config/annotation/authentication/ldap/NamespaceLdapAuthenticationProviderTestsConfigs.java:111 | application/config; deployment unverified | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0003 | spring-security-main/config/src/integration-test/java/org/springframework/security/config/ldap/LdapPasswordComparisonAuthenticationManagerFactoryITests.java:70 | application/config; deployment unverified | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0004 | spring-security-main/config/src/main/java/org/springframework/security/config/annotation/web/configurers/oauth2/server/authorization/DefaultOAuth2TokenCustomizers.java:146 | application/config; deployment unverified | MessageDigest / SHA-256 | hash/mac/key-review |
| F0005 | spring-security-main/config/src/test/java/org/springframework/security/config/annotation/authentication/NamespacePasswordEncoderTests.java:77 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0006 | spring-security-main/config/src/test/java/org/springframework/security/config/annotation/authentication/NamespacePasswordEncoderTests.java:94 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0007 | spring-security-main/config/src/test/java/org/springframework/security/config/annotation/authentication/NamespacePasswordEncoderTests.java:119 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0008 | spring-security-main/config/src/test/java/org/springframework/security/config/annotation/authentication/PasswordEncoderConfigurerTests.java:81 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0009 | spring-security-main/config/src/test/java/org/springframework/security/config/annotation/authentication/PasswordEncoderConfigurerTests.java:103 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0010 | spring-security-main/config/src/test/java/org/springframework/security/config/annotation/authentication/configuration/AuthenticationConfigurationTests.java:574 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0011 | spring-security-main/config/src/test/java/org/springframework/security/config/annotation/web/configurers/oauth2/client/OidcLogoutConfigurerTests.java:603 | test | KeyPairGenerator / RSA | public-key-review |
| F0012 | spring-security-main/config/src/test/java/org/springframework/security/config/annotation/web/configurers/oauth2/server/authorization/OAuth2RefreshTokenGrantTests.java:433 | test | MessageDigest / SHA-256 | hash/mac/key-review |
| F0013 | spring-security-main/config/src/test/java/org/springframework/security/config/annotation/web/configurers/oauth2/server/resource/DPoPAuthenticationTests.java:260 | test | MessageDigest / SHA-256 | hash/mac/key-review |
| F0014 | spring-security-main/config/src/test/java/org/springframework/security/config/annotation/web/configurers/oauth2/server/resource/OAuth2ResourceServerConfigurerTests.java:2346 | test | KeyFactory / RSA | public-key-review |
| F0015 | spring-security-main/config/src/test/java/org/springframework/security/config/annotation/web/reactive/EnableWebFluxSecurityTests.java:349 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0016 | spring-security-main/config/src/test/java/org/springframework/security/config/web/server/OAuth2ResourceServerSpecTests.java:736 | test | KeyFactory / RSA | public-key-review |
| F0017 | spring-security-main/config/src/test/java/org/springframework/security/config/web/server/OidcLogoutSpecTests.java:724 | test | KeyPairGenerator / RSA | public-key-review |
| F0018 | spring-security-main/core/src/main/java/org/springframework/security/converter/RsaKeyConverters.java:154 | application/config; deployment unverified | KeyFactory / RSA | public-key-review |
| F0019 | spring-security-main/core/src/main/java/org/springframework/security/core/token/Sha512DigestUtils.java:45 | application/config; deployment unverified | MessageDigest / SHA-512 | hash/mac/key-review |
| F0020 | spring-security-main/core/src/test/java/org/springframework/security/authentication/dao/DaoAuthenticationProviderTests.java:328 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0021 | spring-security-main/core/src/test/java/org/springframework/security/authentication/dao/DaoAuthenticationProviderTests.java:403 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0022 | spring-security-main/core/src/test/java/org/springframework/security/authentication/dao/DaoAuthenticationProviderTests.java:436 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0023 | spring-security-main/core/src/test/java/org/springframework/security/authentication/dao/DaoAuthenticationProviderTests.java:469 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0024 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/argon2/Argon2PasswordEncoder.java:79 | application/config; deployment unverified | PasswordEncoder / Argon2PasswordEncoder | password-storage-review |
| F0025 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/argon2/Argon2PasswordEncoder.java:96 | application/config; deployment unverified | PasswordEncoder / Argon2PasswordEncoder | password-storage-review |
| F0026 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/argon2/Argon2PasswordEncoder.java:106 | application/config; deployment unverified | PasswordEncoder / Argon2PasswordEncoder | password-storage-review |
| F0027 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/argon2/Argon2PasswordEncoder.java:123 | application/config; deployment unverified | PasswordEncoder / Argon2BytesGenerator | password-storage-review |
| F0028 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/argon2/Argon2PasswordEncoder.java:140 | application/config; deployment unverified | PasswordEncoder / Argon2BytesGenerator | password-storage-review |
| F0029 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/bcrypt/BCryptPasswordEncoder.java:50 | application/config; deployment unverified | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0030 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/bcrypt/BCryptPasswordEncoder.java:58 | application/config; deployment unverified | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0031 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/bcrypt/BCryptPasswordEncoder.java:66 | application/config; deployment unverified | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0032 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/bcrypt/BCryptPasswordEncoder.java:75 | application/config; deployment unverified | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0033 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/bcrypt/BCryptPasswordEncoder.java:84 | application/config; deployment unverified | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0034 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/bcrypt/BCryptPasswordEncoder.java:93 | application/config; deployment unverified | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0035 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/bcrypt/BCryptPasswordEncoder.java:104 | application/config; deployment unverified | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0036 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/CipherUtils.java:59 | application/config; deployment unverified | SecretKeyFactory / &lt;dynamic&gt; | unresolved |
| F0037 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/CipherUtils.java:75 | application/config; deployment unverified | Cipher / &lt;dynamic&gt; | unresolved |
| F0038 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/KeyStoreKeyFactory.java:91 | application/config; deployment unverified | KeyFactory / RSA | public-key-review |
| F0039 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaKeyHelper.java:93 | application/config; deployment unverified | KeyFactory / RSA | public-key-review |
| F0040 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaKeyHelper.java:156 | application/config; deployment unverified | KeyPairGenerator / RSA | public-key-review |
| F0041 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaKeyHelper.java:249 | application/config; deployment unverified | KeyFactory / RSA | public-key-review |
| F0042 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaRawEncryptor.java:122 | application/config; deployment unverified | Cipher / &lt;dynamic&gt; | unresolved |
| F0043 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaRawEncryptor.java:146 | application/config; deployment unverified | Cipher / &lt;dynamic&gt; | unresolved |
| F0044 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaSecretEncryptor.java:184 | application/config; deployment unverified | Cipher / &lt;dynamic&gt; | unresolved |
| F0045 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/encrypt/RsaSecretEncryptor.java:221 | application/config; deployment unverified | Cipher / &lt;dynamic&gt; | unresolved |
| F0046 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/factory/PasswordEncoderFactories.java:75 | application/config; deployment unverified | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0047 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/password/Digester.java:66 | application/config; deployment unverified | MessageDigest / &lt;dynamic&gt; | unresolved |
| F0048 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/password/LdapShaPasswordEncoder.java:113 | application/config; deployment unverified | MessageDigest / SHA | hash/mac/key-review |
| F0049 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/password/Pbkdf2PasswordEncoder.java:174 | application/config; deployment unverified | SecretKeyFactory / &lt;dynamic&gt; | unresolved |
| F0050 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/password/Pbkdf2PasswordEncoder.java:228 | application/config; deployment unverified | SecretKeyFactory / &lt;dynamic&gt; | unresolved |
| F0051 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/password/Pbkdf2PasswordEncoder.java:102 | application/config; deployment unverified | PasswordEncoder / Pbkdf2PasswordEncoder | password-storage-review |
| F0052 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/password/Pbkdf2PasswordEncoder.java:122 | application/config; deployment unverified | PasswordEncoder / Pbkdf2PasswordEncoder | password-storage-review |
| F0053 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/password/Pbkdf2PasswordEncoder.java:142 | application/config; deployment unverified | PasswordEncoder / Pbkdf2PasswordEncoder | password-storage-review |
| F0054 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/password/Pbkdf2PasswordEncoder.java:155 | application/config; deployment unverified | PasswordEncoder / Pbkdf2PasswordEncoder | password-storage-review |
| F0055 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/scrypt/SCryptPasswordEncoder.java:97 | application/config; deployment unverified | PasswordEncoder / SCryptPasswordEncoder | password-storage-review |
| F0056 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/scrypt/SCryptPasswordEncoder.java:134 | application/config; deployment unverified | PasswordEncoder / SCryptPasswordEncoder | password-storage-review |
| F0057 | spring-security-main/crypto/src/main/java/org/springframework/security/crypto/scrypt/SCryptPasswordEncoder.java:144 | application/config; deployment unverified | PasswordEncoder / SCryptPasswordEncoder | password-storage-review |
| F0058 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/argon2/Argon2PasswordEncoderTests.java:76 | test | PasswordEncoder / Argon2PasswordEncoder | password-storage-review |
| F0059 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/argon2/Argon2PasswordEncoderTests.java:89 | test | PasswordEncoder / Argon2PasswordEncoder | password-storage-review |
| F0060 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/argon2/Argon2PasswordEncoderTests.java:96 | test | PasswordEncoder / Argon2PasswordEncoder | password-storage-review |
| F0061 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/argon2/Argon2PasswordEncoderTests.java:128 | test | PasswordEncoder / Argon2PasswordEncoder | password-storage-review |
| F0062 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/argon2/Argon2PasswordEncoderTests.java:160 | test | PasswordEncoder / Argon2PasswordEncoder | password-storage-review |
| F0063 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/argon2/Argon2PasswordEncoderTests.java:161 | test | PasswordEncoder / Argon2PasswordEncoder | password-storage-review |
| F0064 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/argon2/Argon2PasswordEncoderTests.java:168 | test | PasswordEncoder / Argon2PasswordEncoder | password-storage-review |
| F0065 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/argon2/Argon2PasswordEncoderTests.java:169 | test | PasswordEncoder / Argon2PasswordEncoder | password-storage-review |
| F0066 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/argon2/Argon2PasswordEncoderTests.java:176 | test | PasswordEncoder / Argon2PasswordEncoder | password-storage-review |
| F0067 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/argon2/Argon2PasswordEncoderTests.java:177 | test | PasswordEncoder / Argon2PasswordEncoder | password-storage-review |
| F0068 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/argon2/Argon2PasswordEncoderTests.java:184 | test | PasswordEncoder / Argon2PasswordEncoder | password-storage-review |
| F0069 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/argon2/Argon2PasswordEncoderTests.java:185 | test | PasswordEncoder / Argon2PasswordEncoder | password-storage-review |
| F0070 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/bcrypt/BCryptPasswordEncoderTests.java:39 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0071 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/bcrypt/BCryptPasswordEncoderTests.java:66 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0072 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/bcrypt/BCryptPasswordEncoderTests.java:82 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0073 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/bcrypt/BCryptPasswordEncoderTests.java:90 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0074 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/bcrypt/BCryptPasswordEncoderTests.java:105 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0075 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/bcrypt/BCryptPasswordEncoderTests.java:112 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0076 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/bcrypt/BCryptPasswordEncoderTests.java:119 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0077 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/bcrypt/BCryptPasswordEncoderTests.java:126 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0078 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/bcrypt/BCryptPasswordEncoderTests.java:133 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0079 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/bcrypt/BCryptPasswordEncoderTests.java:140 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0080 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/bcrypt/BCryptPasswordEncoderTests.java:145 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0081 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/bcrypt/BCryptPasswordEncoderTests.java:150 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0082 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/bcrypt/BCryptPasswordEncoderTests.java:157 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0083 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/bcrypt/BCryptPasswordEncoderTests.java:173 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0084 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/bcrypt/BCryptPasswordEncoderTests.java:174 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0085 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/bcrypt/BCryptPasswordEncoderTests.java:247 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0086 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/encrypt/CryptoAssumptions.java:43 | test | Cipher / &lt;dynamic&gt; | unresolved |
| F0087 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/password/Pbkdf2PasswordEncoderTests.java:31 | test | PasswordEncoder / Pbkdf2PasswordEncoder | password-storage-review |
| F0088 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/password/Pbkdf2PasswordEncoderTests.java:33 | test | PasswordEncoder / Pbkdf2PasswordEncoder | password-storage-review |
| F0089 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/password/Pbkdf2PasswordEncoderTests.java:224 | test | PasswordEncoder / Pbkdf2PasswordEncoder | password-storage-review |
| F0090 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/password4j/PasswordCompatibilityTests.java:45 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0091 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/password4j/PasswordCompatibilityTests.java:59 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0092 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/password4j/PasswordCompatibilityTests.java:70 | test | PasswordEncoder / Argon2PasswordEncoder | password-storage-review |
| F0093 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/password4j/PasswordCompatibilityTests.java:84 | test | PasswordEncoder / Argon2PasswordEncoder | password-storage-review |
| F0094 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/password4j/PasswordCompatibilityTests.java:95 | test | PasswordEncoder / SCryptPasswordEncoder | password-storage-review |
| F0095 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/password4j/PasswordCompatibilityTests.java:109 | test | PasswordEncoder / SCryptPasswordEncoder | password-storage-review |
| F0096 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/scrypt/SCryptPasswordEncoderTests.java:55 | test | PasswordEncoder / SCryptPasswordEncoder | password-storage-review |
| F0097 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/scrypt/SCryptPasswordEncoderTests.java:98 | test | PasswordEncoder / SCryptPasswordEncoder | password-storage-review |
| F0098 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/scrypt/SCryptPasswordEncoderTests.java:104 | test | PasswordEncoder / SCryptPasswordEncoder | password-storage-review |
| F0099 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/scrypt/SCryptPasswordEncoderTests.java:110 | test | PasswordEncoder / SCryptPasswordEncoder | password-storage-review |
| F0100 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/scrypt/SCryptPasswordEncoderTests.java:115 | test | PasswordEncoder / SCryptPasswordEncoder | password-storage-review |
| F0101 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/scrypt/SCryptPasswordEncoderTests.java:120 | test | PasswordEncoder / SCryptPasswordEncoder | password-storage-review |
| F0102 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/scrypt/SCryptPasswordEncoderTests.java:144 | test | PasswordEncoder / SCryptPasswordEncoder | password-storage-review |
| F0103 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/scrypt/SCryptPasswordEncoderTests.java:145 | test | PasswordEncoder / SCryptPasswordEncoder | password-storage-review |
| F0104 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/scrypt/SCryptPasswordEncoderTests.java:153 | test | PasswordEncoder / SCryptPasswordEncoder | password-storage-review |
| F0105 | spring-security-main/crypto/src/test/java/org/springframework/security/crypto/scrypt/SCryptPasswordEncoderTests.java:154 | test | PasswordEncoder / SCryptPasswordEncoder | password-storage-review |
| F0106 | spring-security-main/docs/src/test/java/org/springframework/security/docs/features/authentication/authenticationpasswordstoragebcrypt/BCryptPasswordEncoderUsage.java:11 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0107 | spring-security-main/docs/src/test/java/org/springframework/security/docs/features/authentication/authenticationpasswordstoragedpe/DelegatingPasswordEncoderUsage.java:28 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0108 | spring-security-main/docs/src/test/java/org/springframework/security/docs/features/integrations/springsecuritycryptopasswordencoders/CryptoPasswordEncodingTests.java:32 | test | PasswordEncoder / BCryptPasswordEncoder | password-storage-review |
| F0109 | spring-security-main/oauth2/oauth2-authorization-server/src/main/java/org/springframework/security/oauth2/server/authorization/authentication/CodeVerifierAuthenticator.java:162 | application/config; deployment unverified | MessageDigest / SHA-256 | hash/mac/key-review |
| F0110 | spring-security-main/oauth2/oauth2-authorization-server/src/main/java/org/springframework/security/oauth2/server/authorization/authentication/OAuth2AuthorizationCodeAuthenticationProvider.java:361 | application/config; deployment unverified | MessageDigest / SHA-256 | hash/mac/key-review |
| F0111 | spring-security-main/oauth2/oauth2-authorization-server/src/main/java/org/springframework/security/oauth2/server/authorization/oidc/authentication/OidcLogoutAuthenticationProvider.java:235 | application/config; deployment unverified | MessageDigest / SHA-256 | hash/mac/key-review |
| F0112 | spring-security-main/oauth2/oauth2-authorization-server/src/test/java/org/springframework/security/oauth2/server/authorization/authentication/OAuth2AuthorizationCodeAuthenticationProviderTests.java:814 | test | MessageDigest / SHA-256 | hash/mac/key-review |
| F0113 | spring-security-main/oauth2/oauth2-authorization-server/src/test/java/org/springframework/security/oauth2/server/authorization/oidc/authentication/OidcLogoutAuthenticationProviderTests.java:585 | test | MessageDigest / SHA-256 | hash/mac/key-review |
| F0114 | spring-security-main/oauth2/oauth2-authorization-server/src/test/java/org/springframework/security/oauth2/server/authorization/util/X509CertificateUtils.java:75 | test | KeyPairGenerator / RSA | public-key-review |
| F0115 | spring-security-main/oauth2/oauth2-client/src/main/java/org/springframework/security/oauth2/client/oidc/authentication/OidcAuthorizationCodeAuthenticationProvider.java:263 | application/config; deployment unverified | MessageDigest / SHA-256 | hash/mac/key-review |
| F0116 | spring-security-main/oauth2/oauth2-client/src/main/java/org/springframework/security/oauth2/client/oidc/authentication/OidcAuthorizationCodeReactiveAuthenticationManager.java:255 | application/config; deployment unverified | MessageDigest / SHA-256 | hash/mac/key-review |
| F0117 | spring-security-main/oauth2/oauth2-client/src/main/java/org/springframework/security/oauth2/client/web/DefaultOAuth2AuthorizationRequestResolver.java:297 | application/config; deployment unverified | MessageDigest / SHA-256 | hash/mac/key-review |
| F0118 | spring-security-main/oauth2/oauth2-client/src/main/java/org/springframework/security/oauth2/client/web/OAuth2AuthorizationRequestCustomizers.java:106 | application/config; deployment unverified | MessageDigest / SHA-256 | hash/mac/key-review |
| F0119 | spring-security-main/oauth2/oauth2-client/src/main/java/org/springframework/security/oauth2/client/web/server/DefaultServerOAuth2AuthorizationRequestResolver.java:291 | application/config; deployment unverified | MessageDigest / SHA-256 | hash/mac/key-review |
| F0120 | spring-security-main/oauth2/oauth2-client/src/test/java/org/springframework/security/oauth2/client/endpoint/NimbusJwtClientAuthenticationParametersConverterTests.java:266 | test | KeyPairGenerator / RSA | public-key-review |
| F0121 | spring-security-main/oauth2/oauth2-jose/src/main/java/org/springframework/security/oauth2/jwt/DPoPProofJwtDecoderFactory.java:249 | application/config; deployment unverified | MessageDigest / SHA-256 | hash/mac/key-review |
| F0122 | spring-security-main/oauth2/oauth2-jose/src/main/java/org/springframework/security/oauth2/jwt/DPoPProofReplayValidator.java:168 | application/config; deployment unverified | MessageDigest / SHA-256 | hash/mac/key-review |
| F0123 | spring-security-main/oauth2/oauth2-jose/src/main/java/org/springframework/security/oauth2/jwt/X509CertificateThumbprintValidator.java:114 | application/config; deployment unverified | MessageDigest / SHA-256 | hash/mac/key-review |
| F0124 | spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jose/TestJwks.java:42 | test | KeyPairGenerator / RSA | public-key-review |
| F0125 | spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jose/TestKeys.java:47 | test | KeyFactory / RSA | public-key-review |
| F0126 | spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jose/TestKeys.java:137 | test | KeyPairGenerator / EC | public-key-review |
| F0127 | spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jose/X509CertificateUtils.java:76 | test | KeyPairGenerator / RSA | public-key-review |
| F0128 | spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jwt/NimbusJwtDecoderTests.java:141 | test | KeyFactory / RSA | public-key-review |
| F0129 | spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jwt/NimbusJwtEncoderDecoderTests.java:57 | test | KeyGenerator / HmacSHA256 | hash/mac/key-review |
| F0130 | spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jwt/NimbusJwtEncoderDecoderTests.java:72 | test | KeyPairGenerator / RSA | public-key-review |
| F0131 | spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jwt/NimbusJwtEncoderDecoderTests.java:90 | test | KeyPairGenerator / EC | public-key-review |
| F0132 | spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jwt/NimbusReactiveJwtDecoderTests.java:127 | test | KeyFactory / RSA | public-key-review |
| F0133 | spring-security-main/oauth2/oauth2-jose/src/test/java/org/springframework/security/oauth2/jwt/NimbusReactiveJwtDecoderTests.java:163 | test | KeyFactory / RSA | public-key-review |
| F0134 | spring-security-main/oauth2/oauth2-resource-server/src/test/java/org/springframework/security/oauth2/server/resource/authentication/DPoPAuthenticationProviderTests.java:319 | test | MessageDigest / SHA-256 | hash/mac/key-review |
| F0135 | spring-security-main/web/src/main/java/org/springframework/security/web/authentication/password/HaveIBeenPwnedRestApiPasswordChecker.java:107 | application/config; deployment unverified | MessageDigest / SHA-1 | classical-crypto-review |
| F0136 | spring-security-main/web/src/main/java/org/springframework/security/web/authentication/password/HaveIBeenPwnedRestApiReactivePasswordChecker.java:102 | application/config; deployment unverified | MessageDigest / SHA-1 | classical-crypto-review |
| F0137 | spring-security-main/web/src/main/java/org/springframework/security/web/authentication/rememberme/TokenBasedRememberMeServices.java:186 | application/config; deployment unverified | MessageDigest / &lt;dynamic&gt; | unresolved |
| F0138 | spring-security-main/web/src/main/java/org/springframework/security/web/authentication/rememberme/TokenBasedRememberMeServices.java:202 | application/config; deployment unverified | MessageDigest / &lt;dynamic&gt; | unresolved |
| F0139 | spring-security-main/web/src/main/java/org/springframework/security/web/authentication/www/DigestAuthUtils.java:183 | application/config; deployment unverified | MessageDigest / MD5 | classical-crypto-review |
| F0140 | spring-security-main/web/src/test/java/org/springframework/security/test/web/CodecTestUtils.java:60 | test | MessageDigest / &lt;dynamic&gt; | unresolved |
| F0141 | spring-security-main/webauthn/src/test/java/org/springframework/security/web/webauthn/management/Webauthn4jRelyingPartyOperationsTests.java:728 | test | KeyPairGenerator / EC | public-key-review |
| F0142 | spring-security-main/webauthn/src/test/java/org/springframework/security/web/webauthn/management/Webauthn4jRelyingPartyOperationsTests.java:734 | test | MessageDigest / SHA-256 | hash/mac/key-review |
| F0143 | spring-security-main/webauthn/src/test/java/org/springframework/security/web/webauthn/management/Webauthn4jRelyingPartyOperationsTests.java:806 | test | Signature / SHA256withECDSA | public-key-review |
| F0144 | spring-security-main/webauthn/src/test/java/org/springframework/security/web/webauthn/management/Webauthn4jRelyingPartyOperationsTests.java:826 | test | MessageDigest / SHA-256 | hash/mac/key-review |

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

Skipped files: 2122; reasons and per-finding recommendations are in assessment.json.

References: [NIST ML-KEM](https://csrc.nist.gov/pubs/fips/203/final), [NIST ML-DSA](https://csrc.nist.gov/pubs/fips/204/final).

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


## Replacement decisions

Application modified/encrypted: **No — assessment only**.

- F0001: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0002: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0003: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0004: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0005: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0006: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0007: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0008: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0009: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0010: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0011: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0012: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0013: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0014: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0015: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0016: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0017: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0018: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0019: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0020: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0021: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0022: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0023: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0024: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0025: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0026: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0027: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0028: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0029: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0030: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0031: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0032: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0033: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0034: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0035: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0036: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0037: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0038: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0039: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0040: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0041: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0042: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0043: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0044: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0045: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0046: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0047: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0048: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0049: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0050: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0051: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0052: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0053: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0054: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0055: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0056: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0057: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0058: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0059: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0060: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0061: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0062: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0063: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0064: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0065: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0066: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0067: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0068: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0069: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0070: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0071: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0072: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0073: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0074: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0075: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0076: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0077: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0078: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0079: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0080: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0081: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0082: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0083: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0084: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0085: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0086: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0087: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0088: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0089: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0090: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0091: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0092: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0093: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0094: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0095: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0096: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0097: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0098: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0099: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0100: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0101: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0102: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0103: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0104: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0105: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0106: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0107: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0108: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0109: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0110: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0111: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0112: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0113: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0114: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0115: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0116: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0117: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0118: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0119: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0120: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0121: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0122: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0123: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0124: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0125: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0126: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0127: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0128: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0129: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0130: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0131: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0132: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0133: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0134: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0135: **Modernize existing cryptography**. Purpose-appropriate modern hash or authenticated encryption. This is a classical security review, separate from PQ migration. Confirm how the primitive is used before choosing its replacement.
- F0136: **Modernize existing cryptography**. Purpose-appropriate modern hash or authenticated encryption. This is a classical security review, separate from PQ migration. Confirm how the primitive is used before choosing its replacement.
- F0137: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0138: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0139: **Modernize existing cryptography**. Purpose-appropriate modern hash or authenticated encryption. This is a classical security review, separate from PQ migration. Confirm how the primitive is used before choosing its replacement.
- F0140: **Algorithm not visible here**. Check which method the program chooses when it runs. The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.
- F0141: **PQ replacement candidate**. Confirm signing vs key-establishment role first. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0142: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
- F0143: **PQ replacement candidate**. ML-DSA / SLH-DSA signatures. Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.
- F0144: **Review parameters and purpose**. No automatic PQ substitution. These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.
