#!/usr/bin/env bash
# Downloads the pinned Spring Security jars that javashorts' J.CLASSPATH = "spring" runs examples with.
# Spring Security 7.2.0 and the Spring Framework 7.1.0 / Micrometer versions its pom declares, plus what the
# examples need around them: spring-web + spring-test (mock requests), Jakarta Servlet API, commons-logging. No Spring Boot.
# Each jar is checked against Maven Central's .sha1. The folder is git-ignored.
set -euo pipefail
cd "$(dirname "$0")"
DEST=lib/spring
REPO=https://repo1.maven.org/maven2
mkdir -p "$DEST"

JARS=(
  org/springframework/security:spring-security-core:7.2.0
  org/springframework/security:spring-security-crypto:7.2.0
  org/springframework/security:spring-security-web:7.2.0
  org/springframework/security:spring-security-config:7.2.0
  org/springframework:spring-core:7.1.0
  org/springframework:spring-beans:7.1.0
  org/springframework:spring-context:7.1.0
  org/springframework:spring-aop:7.1.0
  org/springframework:spring-expression:7.1.0
  org/springframework:spring-web:7.1.0
  org/springframework:spring-test:7.1.0
  io/micrometer:micrometer-observation:1.18.0
  io/micrometer:micrometer-commons:1.18.0
  jakarta/servlet:jakarta.servlet-api:6.1.0
  commons-logging:commons-logging:1.3.5
  org/jspecify:jspecify:1.0.1
)

for j in "${JARS[@]}"; do
  IFS=: read -r group art ver <<<"$j"
  f="$art-$ver.jar"
  url="$REPO/$group/$art/$ver/$f"
  if [[ ! -f "$DEST/$f" ]]; then
    curl -fsSL -o "$DEST/$f.part" "$url"
    want=$(curl -fsSL "$url.sha1" | awk '{print $1}')
    got=$(shasum -a 1 "$DEST/$f.part" | awk '{print $1}')
    if [[ "$want" != "$got" ]]; then
      rm -f "$DEST/$f.part"; echo "sha1 mismatch: $f" >&2; exit 1
    fi
    mv "$DEST/$f.part" "$DEST/$f"
  fi
  echo "ok $f"
done
