# Executive Vulnerability Governance & SLA Report
**Generated:** 2026-12-30 21:51 IST

## Signal-to-Noise Reduction Summary
- **Total Findings Ingested:** 649
- **Raw Scanner 'CRITICAL' Alerts:** 6
- **Verified P1 Immediate Action Items (Score >= 800):** 9

## Prioritized Remediation Queue

| Risk Score | Priority & SLA | Due Date | Asset (Exposure) | CVE ID | CISA KEV | EPSS % | Package -> Fix | Owner |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **840**/1000 | P1 - CRITICAL (48 Hours) | 2027-01-01 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2019-1010022 | NO | 3.25% | `libc-bin` -> `No patch yet` | Core Backend Engineering |
| **840**/1000 | P1 - CRITICAL (48 Hours) | 2027-01-01 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2019-1010022 | NO | 3.25% | `libc6` -> `No patch yet` | Core Backend Engineering |
| **827**/1000 | P1 - CRITICAL (48 Hours) | 2027-01-01 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-8376 | NO | 0.65% | `perl-base` -> `5.40.1-6+deb13u1` | Core Backend Engineering |
| **825**/1000 | P1 - CRITICAL (48 Hours) | 2027-01-01 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-31789 | NO | 0.26% | `libssl3t64` -> `3.5.5-1~deb13u2` | Core Backend Engineering |
| **825**/1000 | P1 - CRITICAL (48 Hours) | 2027-01-01 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-31789 | NO | 0.26% | `openssl` -> `3.5.5-1~deb13u2` | Core Backend Engineering |
| **825**/1000 | P1 - CRITICAL (48 Hours) | 2027-01-01 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-31789 | NO | 0.26% | `openssl-provider-legacy` -> `3.5.5-1~deb13u2` | Core Backend Engineering |
| **813**/1000 | P1 - CRITICAL (48 Hours) | 2027-01-01 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-15467 | NO | 74.87% | `libssl3t64` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **813**/1000 | P1 - CRITICAL (48 Hours) | 2027-01-01 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-15467 | NO | 74.87% | `openssl` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **813**/1000 | P1 - CRITICAL (48 Hours) | 2027-01-01 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-15467 | NO | 74.87% | `openssl-provider-legacy` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **767**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-13221 | NO | 0.54% | `perl-base` -> `5.40.1-6+deb13u1` | Core Backend Engineering |
| **767**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-42496 | NO | 0.57% | `perl-base` -> `5.40.1-6+deb13u1` | Core Backend Engineering |
| **755**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2019-1010023 | NO | 3.07% | `libc-bin` -> `No patch yet` | Core Backend Engineering |
| **755**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2019-1010023 | NO | 3.07% | `libc6` -> `No patch yet` | Core Backend Engineering |
| **707**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-57432 | NO | 0.21% | `perl-base` -> `5.40.1-6+deb13u1` | Core Backend Engineering |
| **684**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-28387 | NO | 0.72% | `libssl3t64` -> `3.5.5-1~deb13u2` | Core Backend Engineering |
| **684**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-28387 | NO | 0.72% | `openssl` -> `3.5.5-1~deb13u2` | Core Backend Engineering |
| **684**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-28387 | NO | 0.72% | `openssl-provider-legacy` -> `3.5.5-1~deb13u2` | Core Backend Engineering |
| **660**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2018-20796 | NO | 5.8% | `libc-bin` -> `No patch yet` | Core Backend Engineering |
| **660**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2018-20796 | NO | 5.8% | `libc6` -> `No patch yet` | Core Backend Engineering |
| **658**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-69720 | NO | 0.51% | `libncursesw6` -> `No patch yet` | Core Backend Engineering |
| **658**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-69720 | NO | 0.51% | `libtinfo6` -> `No patch yet` | Core Backend Engineering |
| **658**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-69720 | NO | 0.51% | `ncurses-base` -> `No patch yet` | Core Backend Engineering |
| **658**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-69720 | NO | 0.51% | `ncurses-bin` -> `No patch yet` | Core Backend Engineering |
| **656**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-89161 | NO | 0.13% | `libpcre2-8-0` -> `10.46-1~deb13u2` | Core Backend Engineering |
| **643**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2019-9192 | NO | 2.45% | `libc-bin` -> `No patch yet` | Core Backend Engineering |
| **643**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2019-9192 | NO | 2.45% | `libc6` -> `No patch yet` | Core Backend Engineering |
| **635**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-69421 | NO | 1.04% | `libssl3t64` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **635**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-28388 | NO | 0.95% | `libssl3t64` -> `3.5.5-1~deb13u2` | Core Backend Engineering |
| **635**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-28389 | NO | 0.9% | `libssl3t64` -> `3.5.5-1~deb13u2` | Core Backend Engineering |
| **635**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-28390 | NO | 0.86% | `libssl3t64` -> `3.5.5-1~deb13u2` | Core Backend Engineering |
| **635**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-69421 | NO | 1.04% | `openssl` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **635**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-28388 | NO | 0.95% | `openssl` -> `3.5.5-1~deb13u2` | Core Backend Engineering |
| **635**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-28389 | NO | 0.9% | `openssl` -> `3.5.5-1~deb13u2` | Core Backend Engineering |
| **635**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-28390 | NO | 0.86% | `openssl` -> `3.5.5-1~deb13u2` | Core Backend Engineering |
| **635**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-69421 | NO | 1.04% | `openssl-provider-legacy` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **635**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-28388 | NO | 0.95% | `openssl-provider-legacy` -> `3.5.5-1~deb13u2` | Core Backend Engineering |
| **635**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-28389 | NO | 0.9% | `openssl-provider-legacy` -> `3.5.5-1~deb13u2` | Core Backend Engineering |
| **635**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-28390 | NO | 0.86% | `openssl-provider-legacy` -> `3.5.5-1~deb13u2` | Core Backend Engineering |
| **633**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-41992 | NO | 0.62% | `gzip` -> `1.13-1+deb13u1` | Core Backend Engineering |
| **633**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-42497 | NO | 0.5% | `perl-base` -> `5.40.1-6+deb13u1` | Core Backend Engineering |
| **633**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-9538 | NO | 0.53% | `perl-base` -> `No patch yet` | Core Backend Engineering |
| **623**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-89157 | NO | 0.35% | `libpcre2-8-0` -> `10.46-1~deb13u2` | Core Backend Engineering |
| **589**/1000 | P2 - HIGH (7 Days) | 2027-01-06 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-4878 | NO | 0.23% | `libcap2` -> `1:2.75-10+deb13u1` | Core Backend Engineering |
| **547**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-89158 | NO | 0.25% | `libpcre2-8-0` -> `10.46-1~deb13u2` | Core Backend Engineering |
| **547**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-89160 | NO | 0.27% | `libpcre2-8-0` -> `10.46-1~deb13u2` | Core Backend Engineering |
| **513**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-56391 | NO | 0.13% | `coreutils` -> `No patch yet` | Core Backend Engineering |
| **513**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-56392 | NO | 0.15% | `coreutils` -> `No patch yet` | Core Backend Engineering |
| **497**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-89156 | NO | 0.29% | `libpcre2-8-0` -> `10.46-1~deb13u2` | Core Backend Engineering |
| **465**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-5704 | NO | 0.53% | `tar` -> `No patch yet` | Core Backend Engineering |
| **464**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2022-0563 | NO | 0.46% | `bsdutils` -> `No patch yet` | Core Backend Engineering |
| **464**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2022-0563 | NO | 0.46% | `libblkid1` -> `No patch yet` | Core Backend Engineering |
| **464**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2022-0563 | NO | 0.46% | `liblastlog2-2` -> `No patch yet` | Core Backend Engineering |
| **464**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2022-0563 | NO | 0.46% | `libmount1` -> `No patch yet` | Core Backend Engineering |
| **464**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2022-0563 | NO | 0.46% | `libsmartcols1` -> `No patch yet` | Core Backend Engineering |
| **464**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2022-0563 | NO | 0.46% | `libuuid1` -> `No patch yet` | Core Backend Engineering |
| **464**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2022-0563 | NO | 0.46% | `login` -> `No patch yet` | Core Backend Engineering |
| **464**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2022-0563 | NO | 0.46% | `mount` -> `No patch yet` | Core Backend Engineering |
| **464**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2022-0563 | NO | 0.46% | `util-linux` -> `No patch yet` | Core Backend Engineering |
| **463**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-27171 | NO | 0.24% | `zlib1g` -> `1:1.3.dfsg+really1.3.1-1+deb13u1` | Core Backend Engineering |
| **462**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2019-1010024 | NO | 3.22% | `libc-bin` -> `No patch yet` | Core Backend Engineering |
| **462**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2019-1010024 | NO | 3.22% | `libc6` -> `No patch yet` | Core Backend Engineering |
| **461**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-11187 | NO | 7.71% | `libssl3t64` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **461**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-11187 | NO | 7.71% | `openssl` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **461**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-11187 | NO | 7.71% | `openssl-provider-legacy` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **458**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2019-1010025 | NO | 2.48% | `libc-bin` -> `No patch yet` | Core Backend Engineering |
| **458**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2019-1010025 | NO | 2.48% | `libc6` -> `No patch yet` | Core Backend Engineering |
| **448**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-3184 | NO | 0.52% | `bsdutils` -> `No patch yet` | Core Backend Engineering |
| **448**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-3184 | NO | 0.52% | `libblkid1` -> `No patch yet` | Core Backend Engineering |
| **448**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-3184 | NO | 0.52% | `liblastlog2-2` -> `No patch yet` | Core Backend Engineering |
| **448**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-34743 | NO | 0.57% | `liblzma5` -> `5.8.1-1+deb13u1` | Core Backend Engineering |
| **448**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-3184 | NO | 0.52% | `libmount1` -> `No patch yet` | Core Backend Engineering |
| **448**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-3184 | NO | 0.52% | `libsmartcols1` -> `No patch yet` | Core Backend Engineering |
| **448**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-3184 | NO | 0.52% | `libuuid1` -> `No patch yet` | Core Backend Engineering |
| **448**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-3184 | NO | 0.52% | `login` -> `No patch yet` | Core Backend Engineering |
| **448**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-3184 | NO | 0.52% | `mount` -> `No patch yet` | Core Backend Engineering |
| **448**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-3184 | NO | 0.52% | `util-linux` -> `No patch yet` | Core Backend Engineering |
| **447**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2023-31437 | NO | 0.34% | `libsystemd0` -> `No patch yet` | Core Backend Engineering |
| **447**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2023-31438 | NO | 0.33% | `libsystemd0` -> `No patch yet` | Core Backend Engineering |
| **447**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2023-31439 | NO | 0.35% | `libsystemd0` -> `No patch yet` | Core Backend Engineering |
| **447**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2023-31437 | NO | 0.34% | `libudev1` -> `No patch yet` | Core Backend Engineering |
| **447**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2023-31438 | NO | 0.33% | `libudev1` -> `No patch yet` | Core Backend Engineering |
| **447**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2023-31439 | NO | 0.35% | `libudev1` -> `No patch yet` | Core Backend Engineering |
| **446**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-13595 | NO | 0.16% | `bsdutils` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **446**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-13595 | NO | 0.16% | `libblkid1` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **446**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-13595 | NO | 0.16% | `liblastlog2-2` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **446**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-13595 | NO | 0.16% | `libmount1` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **446**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-13595 | NO | 0.16% | `libsmartcols1` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **446**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-13595 | NO | 0.16% | `libuuid1` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **446**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-13595 | NO | 0.16% | `login` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **446**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-13595 | NO | 0.16% | `mount` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **446**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-13595 | NO | 0.16% | `util-linux` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **441**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-45447 | NO | 4.0% | `libssl3t64` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **441**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-45447 | NO | 4.0% | `openssl` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **441**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-45447 | NO | 4.0% | `openssl-provider-legacy` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **440**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2005-2541 | NO | 3.88% | `tar` -> `No patch yet` | Core Backend Engineering |
| **434**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2010-4756 | NO | 2.63% | `libc-bin` -> `No patch yet` | Core Backend Engineering |
| **434**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2010-4756 | NO | 2.63% | `libc6` -> `No patch yet` | Core Backend Engineering |
| **429**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-109518 | NO | 1.67% | `apt` -> `3.0.4` | Core Backend Engineering |
| **429**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-109518 | NO | 1.67% | `libapt-pkg7.0` -> `3.0.4` | Core Backend Engineering |
| **429**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-18798 | NO | 1.67% | `libssl3t64` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **429**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-18798 | NO | 1.67% | `openssl` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **429**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-18798 | NO | 1.67% | `openssl-provider-legacy` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **428**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-119586 | NO | 1.58% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **428**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-63076 | NO | 1.57% | `libssl3t64` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **428**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-63076 | NO | 1.57% | `openssl` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **428**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-63076 | NO | 1.57% | `openssl-provider-legacy` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **426**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-34182 | NO | 1.17% | `libssl3t64` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **426**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-34183 | NO | 1.05% | `libssl3t64` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **426**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-42764 | NO | 1.17% | `libssl3t64` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **426**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-75806 | NO | 1.2% | `libssl3t64` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **426**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-14457 | NO | 1.15% | `libssl3t64` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **426**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-34182 | NO | 1.17% | `openssl` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **426**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-34183 | NO | 1.05% | `openssl` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **426**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-42764 | NO | 1.17% | `openssl` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **426**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-75806 | NO | 1.2% | `openssl` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **426**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-14457 | NO | 1.15% | `openssl` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **426**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-34182 | NO | 1.17% | `openssl-provider-legacy` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **426**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-34183 | NO | 1.05% | `openssl-provider-legacy` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **426**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-42764 | NO | 1.17% | `openssl-provider-legacy` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **426**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-75806 | NO | 1.2% | `openssl-provider-legacy` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **426**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-14457 | NO | 1.15% | `openssl-provider-legacy` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **426**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-148636 | NO | 1.1% | `perl-base` -> `No patch yet` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | TEMP-0841856-B18BAF | NO | 1.0% | `bash` -> `No patch yet` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | DSA-6572-1 | NO | 1.0% | `ca-certificates` -> `20250419+deb13u1` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | DSA-6549-1 | NO | 1.0% | `liblzma5` -> `5.8.1-1+deb13u2` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | TEMP-0000000-071C74 | NO | 1.0% | `liblzma5` -> `No patch yet` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | TEMP-0000000-6EAC3E | NO | 1.0% | `liblzma5` -> `No patch yet` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | TEMP-0000000-BA0480 | NO | 1.0% | `liblzma5` -> `No patch yet` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | TEMP-1147318-639065 | NO | 1.0% | `liblzma5` -> `5.8.1-1+deb13u2` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | TEMP-0000000-402D17 | NO | 1.0% | `libseccomp2` -> `No patch yet` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | TEMP-0000000-414660 | NO | 1.0% | `libseccomp2` -> `No patch yet` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | TEMP-0000000-43231F | NO | 1.0% | `libseccomp2` -> `No patch yet` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | TEMP-0000000-AE2C66 | NO | 1.0% | `libseccomp2` -> `No patch yet` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | TEMP-0000000-ED49F3 | NO | 1.0% | `libseccomp2` -> `No patch yet` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | TEMP-0000000-F88C7E | NO | 1.0% | `libseccomp2` -> `No patch yet` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | TEMP-0000000-FCA4C0 | NO | 1.0% | `libseccomp2` -> `No patch yet` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-84782 | NO | 0.89% | `libssl3t64` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-31790 | NO | 1.01% | `libssl3t64` -> `3.5.5-1~deb13u2` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-63072 | NO | 0.9% | `libssl3t64` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-69420 | NO | 1.04% | `libssl3t64` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-34180 | NO | 0.99% | `libssl3t64` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-42766 | NO | 1.02% | `libssl3t64` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-63073 | NO | 1.05% | `libssl3t64` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-7383 | NO | 0.95% | `libssl3t64` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-133887 | NO | 0.96% | `libssl3t64` -> `No patch yet` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2007-5686 | NO | 0.94% | `login.defs` -> `No patch yet` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | TEMP-0628843-DBAD28 | NO | 1.0% | `login.defs` -> `No patch yet` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-84782 | NO | 0.89% | `openssl` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-31790 | NO | 1.01% | `openssl` -> `3.5.5-1~deb13u2` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-63072 | NO | 0.9% | `openssl` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-69420 | NO | 1.04% | `openssl` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-34180 | NO | 0.99% | `openssl` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-42766 | NO | 1.02% | `openssl` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-63073 | NO | 1.05% | `openssl` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-7383 | NO | 0.95% | `openssl` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-133887 | NO | 0.96% | `openssl` -> `No patch yet` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-84782 | NO | 0.89% | `openssl-provider-legacy` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-31790 | NO | 1.01% | `openssl-provider-legacy` -> `3.5.5-1~deb13u2` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-63072 | NO | 0.9% | `openssl-provider-legacy` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-69420 | NO | 1.04% | `openssl-provider-legacy` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-34180 | NO | 0.99% | `openssl-provider-legacy` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-42766 | NO | 1.02% | `openssl-provider-legacy` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-63073 | NO | 1.05% | `openssl-provider-legacy` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-7383 | NO | 0.95% | `openssl-provider-legacy` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-133887 | NO | 0.96% | `openssl-provider-legacy` -> `No patch yet` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2007-5686 | NO | 0.94% | `passwd` -> `No patch yet` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | TEMP-0628843-DBAD28 | NO | 1.0% | `passwd` -> `No patch yet` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-147836 | NO | 1.0% | `perl-base` -> `No patch yet` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-147837 | NO | 1.0% | `perl-base` -> `No patch yet` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | TEMP-0517018-A83CE6 | NO | 1.0% | `sysvinit-utils` -> `No patch yet` | Core Backend Engineering |
| **425**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | TEMP-0290435-0B57B5 | NO | 1.0% | `tar` -> `No patch yet` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-14456 | NO | 0.7% | `libssl3t64` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-69419 | NO | 0.67% | `libssl3t64` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-45445 | NO | 0.69% | `libssl3t64` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-54873 | NO | 0.71% | `libssl3t64` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-15468 | NO | 0.84% | `libssl3t64` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-121481 | NO | 0.74% | `libssl3t64` -> `No patch yet` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-35191 | NO | 0.74% | `libssl3t64` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-42768 | NO | 0.8% | `libssl3t64` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-84785 | NO | 0.72% | `libssl3t64` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-9076 | NO | 0.69% | `libssl3t64` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-124851 | NO | 0.71% | `libzstd1` -> `1.5.7+dfsg-1+deb13u1` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-14456 | NO | 0.7% | `openssl` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-69419 | NO | 0.67% | `openssl` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-45445 | NO | 0.69% | `openssl` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-54873 | NO | 0.71% | `openssl` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-15468 | NO | 0.84% | `openssl` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-121481 | NO | 0.74% | `openssl` -> `No patch yet` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-35191 | NO | 0.74% | `openssl` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-42768 | NO | 0.8% | `openssl` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-84785 | NO | 0.72% | `openssl` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-9076 | NO | 0.69% | `openssl` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-14456 | NO | 0.7% | `openssl-provider-legacy` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-69419 | NO | 0.67% | `openssl-provider-legacy` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-45445 | NO | 0.69% | `openssl-provider-legacy` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-54873 | NO | 0.71% | `openssl-provider-legacy` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-15468 | NO | 0.84% | `openssl-provider-legacy` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-121481 | NO | 0.74% | `openssl-provider-legacy` -> `No patch yet` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-35191 | NO | 0.74% | `openssl-provider-legacy` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-42768 | NO | 0.8% | `openssl-provider-legacy` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-84785 | NO | 0.72% | `openssl-provider-legacy` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-9076 | NO | 0.69% | `openssl-provider-legacy` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-151128 | NO | 0.75% | `perl-base` -> `No patch yet` | Core Backend Engineering |
| **424**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-151129 | NO | 0.82% | `perl-base` -> `No patch yet` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-114691 | NO | 0.62% | `gcc-14-base` -> `No patch yet` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-115455 | NO | 0.53% | `gcc-14-base` -> `No patch yet` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-95619 | NO | 0.61% | `gcc-14-base` -> `No patch yet` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-115456 | NO | 0.55% | `gcc-14-base` -> `No patch yet` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-0915 | NO | 0.66% | `libc-bin` -> `2.41-12+deb13u2` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-5450 | NO | 0.58% | `libc-bin` -> `2.41-12+deb13u4` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-15281 | NO | 0.53% | `libc-bin` -> `2.41-12+deb13u2` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-0915 | NO | 0.66% | `libc6` -> `2.41-12+deb13u2` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-5450 | NO | 0.58% | `libc6` -> `2.41-12+deb13u4` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-15281 | NO | 0.53% | `libc6` -> `2.41-12+deb13u2` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-114691 | NO | 0.62% | `libgcc-s1` -> `No patch yet` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-115455 | NO | 0.53% | `libgcc-s1` -> `No patch yet` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-95619 | NO | 0.61% | `libgcc-s1` -> `No patch yet` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-115456 | NO | 0.55% | `libgcc-s1` -> `No patch yet` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-154740 | NO | 0.55% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-119378 | NO | 0.48% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-70873 | NO | 0.49% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-107494 | NO | 0.5% | `libssl3t64` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-124709 | NO | 0.52% | `libssl3t64` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-42772 | NO | 0.49% | `libssl3t64` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-54872 | NO | 0.48% | `libssl3t64` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-54875 | NO | 0.49% | `libssl3t64` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-75804 | NO | 0.54% | `libssl3t64` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-84784 | NO | 0.62% | `libssl3t64` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-66199 | NO | 0.48% | `libssl3t64` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-120664 | NO | 0.64% | `libssl3t64` -> `No patch yet` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-22796 | NO | 0.61% | `libssl3t64` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-42767 | NO | 0.54% | `libssl3t64` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-42769 | NO | 0.54% | `libssl3t64` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-42770 | NO | 0.49% | `libssl3t64` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-54874 | NO | 0.61% | `libssl3t64` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-63074 | NO | 0.58% | `libssl3t64` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-63075 | NO | 0.56% | `libssl3t64` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-114691 | NO | 0.62% | `libstdc++6` -> `No patch yet` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-115455 | NO | 0.53% | `libstdc++6` -> `No patch yet` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-95619 | NO | 0.61% | `libstdc++6` -> `No patch yet` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-115456 | NO | 0.55% | `libstdc++6` -> `No patch yet` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-107494 | NO | 0.5% | `openssl` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-124709 | NO | 0.52% | `openssl` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-42772 | NO | 0.49% | `openssl` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-54872 | NO | 0.48% | `openssl` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-54875 | NO | 0.49% | `openssl` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-75804 | NO | 0.54% | `openssl` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-84784 | NO | 0.62% | `openssl` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-66199 | NO | 0.48% | `openssl` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-120664 | NO | 0.64% | `openssl` -> `No patch yet` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-22796 | NO | 0.61% | `openssl` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-42767 | NO | 0.54% | `openssl` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-42769 | NO | 0.54% | `openssl` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-42770 | NO | 0.49% | `openssl` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-54874 | NO | 0.61% | `openssl` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-63074 | NO | 0.58% | `openssl` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-63075 | NO | 0.56% | `openssl` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-107494 | NO | 0.5% | `openssl-provider-legacy` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-124709 | NO | 0.52% | `openssl-provider-legacy` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-42772 | NO | 0.49% | `openssl-provider-legacy` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-54872 | NO | 0.48% | `openssl-provider-legacy` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-54875 | NO | 0.49% | `openssl-provider-legacy` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-75804 | NO | 0.54% | `openssl-provider-legacy` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-84784 | NO | 0.62% | `openssl-provider-legacy` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-66199 | NO | 0.48% | `openssl-provider-legacy` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-120664 | NO | 0.64% | `openssl-provider-legacy` -> `No patch yet` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-22796 | NO | 0.61% | `openssl-provider-legacy` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-42767 | NO | 0.54% | `openssl-provider-legacy` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-42769 | NO | 0.54% | `openssl-provider-legacy` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-42770 | NO | 0.49% | `openssl-provider-legacy` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-54874 | NO | 0.61% | `openssl-provider-legacy` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-63074 | NO | 0.58% | `openssl-provider-legacy` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-63075 | NO | 0.56% | `openssl-provider-legacy` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-57433 | NO | 0.54% | `perl-base` -> `5.40.1-6+deb13u1` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-12087 | NO | 0.57% | `perl-base` -> `5.40.1-6+deb13u1` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-19487 | NO | 0.59% | `perl-base` -> `5.40.1-6+deb13u1` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-40558 | NO | 0.51% | `perl-base` -> `No patch yet` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-48959 | NO | 0.58% | `perl-base` -> `5.40.1-6+deb13u1` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-82560 | NO | 0.55% | `perl-base` -> `No patch yet` | Core Backend Engineering |
| **423**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-85091 | NO | 0.56% | `zlib1g` -> `1:1.3.dfsg+really1.3.1-1+deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-5278 | NO | 0.32% | `coreutils` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53910 | NO | 0.29% | `diffutils` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-2219 | NO | 0.45% | `dpkg` -> `1.22.22` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-102010 | NO | 0.46% | `gcc-14-base` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-115819 | NO | 0.29% | `libc-bin` -> `2.41-12+deb13u6` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-121757 | NO | 0.43% | `libc-bin` -> `2.41-12+deb13u6` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-121758 | NO | 0.42% | `libc-bin` -> `2.41-12+deb13u6` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-124024 | NO | 0.42% | `libc-bin` -> `2.41-12+deb13u6` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-145112 | NO | 0.42% | `libc-bin` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-146837 | NO | 0.34% | `libc-bin` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-148716 | NO | 0.43% | `libc-bin` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-19499 | NO | 0.3% | `libc-bin` -> `2.41-12+deb13u5` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-4046 | NO | 0.45% | `libc-bin` -> `2.41-12+deb13u3` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-4437 | NO | 0.38% | `libc-bin` -> `2.41-12+deb13u3` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-5928 | NO | 0.42% | `libc-bin` -> `2.41-12+deb13u4` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-6238 | NO | 0.38% | `libc-bin` -> `2.41-12+deb13u5` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-77117 | NO | 0.36% | `libc-bin` -> `2.41-12+deb13u5` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-80489 | NO | 0.34% | `libc-bin` -> `2.41-12+deb13u5` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-8674 | NO | 0.32% | `libc-bin` -> `2.41-12+deb13u5` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-0861 | NO | 0.41% | `libc-bin` -> `2.41-12+deb13u2` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-100290 | NO | 0.38% | `libc-bin` -> `2.41-12+deb13u6` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-126765 | NO | 0.43% | `libc-bin` -> `2.41-12+deb13u6` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-115819 | NO | 0.29% | `libc6` -> `2.41-12+deb13u6` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-121757 | NO | 0.43% | `libc6` -> `2.41-12+deb13u6` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-121758 | NO | 0.42% | `libc6` -> `2.41-12+deb13u6` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-124024 | NO | 0.42% | `libc6` -> `2.41-12+deb13u6` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-145112 | NO | 0.42% | `libc6` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-146837 | NO | 0.34% | `libc6` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-148716 | NO | 0.43% | `libc6` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-19499 | NO | 0.3% | `libc6` -> `2.41-12+deb13u5` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-4046 | NO | 0.45% | `libc6` -> `2.41-12+deb13u3` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-4437 | NO | 0.38% | `libc6` -> `2.41-12+deb13u3` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-5928 | NO | 0.42% | `libc6` -> `2.41-12+deb13u4` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-6238 | NO | 0.38% | `libc6` -> `2.41-12+deb13u5` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-77117 | NO | 0.36% | `libc6` -> `2.41-12+deb13u5` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-80489 | NO | 0.34% | `libc6` -> `2.41-12+deb13u5` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-8674 | NO | 0.32% | `libc6` -> `2.41-12+deb13u5` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-0861 | NO | 0.41% | `libc6` -> `2.41-12+deb13u2` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-100290 | NO | 0.38% | `libc6` -> `2.41-12+deb13u6` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-126765 | NO | 0.43% | `libc6` -> `2.41-12+deb13u6` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-102010 | NO | 0.46% | `libgcc-s1` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-54411 | NO | 0.32% | `libpam-modules` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-54411 | NO | 0.32% | `libpam-modules-bin` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-54411 | NO | 0.32% | `libpam-runtime` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-54411 | NO | 0.32% | `libpam0g` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-86145 | NO | 0.46% | `libpcre2-8-0` -> `10.46-1~deb13u2` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-11824 | NO | 0.31% | `libsqlite3-0` -> `3.46.1-7+deb13u2` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-119373 | NO | 0.32% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-119374 | NO | 0.34% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-154739 | NO | 0.37% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-7709 | NO | 0.42% | `libsqlite3-0` -> `3.46.1-7+deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-119375 | NO | 0.35% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-119376 | NO | 0.34% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-119591 | NO | 0.42% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-145576 | NO | 0.31% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-154741 | NO | 0.33% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-154742 | NO | 0.43% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-156328 | NO | 0.32% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-156329 | NO | 0.32% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-156332 | NO | 0.31% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-156334 | NO | 0.29% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-159454 | NO | 0.41% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-159457 | NO | 0.35% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-159445 | NO | 0.32% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-159448 | NO | 0.32% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-159449 | NO | 0.33% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-159451 | NO | 0.34% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-159459 | NO | 0.29% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-159502 | NO | 0.34% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-159504 | NO | 0.38% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-107496 | NO | 0.4% | `libssl3t64` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-121482 | NO | 0.32% | `libssl3t64` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-2673 | NO | 0.46% | `libssl3t64` -> `3.5.5-1~deb13u2` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-72897 | NO | 0.4% | `libssl3t64` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-75805 | NO | 0.36% | `libssl3t64` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-77696 | NO | 0.45% | `libssl3t64` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-84786 | NO | 0.32% | `libssl3t64` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-95690 | NO | 0.36% | `libssl3t64` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-95691 | NO | 0.29% | `libssl3t64` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-95692 | NO | 0.45% | `libssl3t64` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-120666 | NO | 0.4% | `libssl3t64` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-34181 | NO | 0.38% | `libssl3t64` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-35189 | NO | 0.38% | `libssl3t64` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-45446 | NO | 0.43% | `libssl3t64` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-88822 | NO | 0.3% | `libssl3t64` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-88823 | NO | 0.34% | `libssl3t64` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-102010 | NO | 0.46% | `libstdc++6` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2013-4392 | NO | 0.47% | `libsystemd0` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2013-4392 | NO | 0.47% | `libudev1` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-150246 | NO | 0.47% | `login.defs` -> `1:4.17.5-0+deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2024-56433 | NO | 0.43% | `login.defs` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-135901 | NO | 0.3% | `login.defs` -> `1:4.17.4-2+deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-107496 | NO | 0.4% | `openssl` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-121482 | NO | 0.32% | `openssl` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-2673 | NO | 0.46% | `openssl` -> `3.5.5-1~deb13u2` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-72897 | NO | 0.4% | `openssl` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-75805 | NO | 0.36% | `openssl` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-77696 | NO | 0.45% | `openssl` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-84786 | NO | 0.32% | `openssl` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-95690 | NO | 0.36% | `openssl` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-95691 | NO | 0.29% | `openssl` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-95692 | NO | 0.45% | `openssl` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-120666 | NO | 0.4% | `openssl` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-34181 | NO | 0.38% | `openssl` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-35189 | NO | 0.38% | `openssl` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-45446 | NO | 0.43% | `openssl` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-88822 | NO | 0.3% | `openssl` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-88823 | NO | 0.34% | `openssl` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-107496 | NO | 0.4% | `openssl-provider-legacy` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-121482 | NO | 0.32% | `openssl-provider-legacy` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-2673 | NO | 0.46% | `openssl-provider-legacy` -> `3.5.5-1~deb13u2` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-72897 | NO | 0.4% | `openssl-provider-legacy` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-75805 | NO | 0.36% | `openssl-provider-legacy` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-77696 | NO | 0.45% | `openssl-provider-legacy` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-84786 | NO | 0.32% | `openssl-provider-legacy` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-95690 | NO | 0.36% | `openssl-provider-legacy` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-95691 | NO | 0.29% | `openssl-provider-legacy` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-95692 | NO | 0.45% | `openssl-provider-legacy` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-120666 | NO | 0.4% | `openssl-provider-legacy` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-34181 | NO | 0.38% | `openssl-provider-legacy` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-35189 | NO | 0.38% | `openssl-provider-legacy` -> `3.5.7-1~deb13u3` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-45446 | NO | 0.43% | `openssl-provider-legacy` -> `3.5.6-1~deb13u2` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-88822 | NO | 0.3% | `openssl-provider-legacy` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-88823 | NO | 0.34% | `openssl-provider-legacy` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-150246 | NO | 0.47% | `passwd` -> `1:4.17.5-0+deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2024-56433 | NO | 0.43% | `passwd` -> `No patch yet` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-135901 | NO | 0.3% | `passwd` -> `1:4.17.4-2+deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-48962 | NO | 0.45% | `perl-base` -> `5.40.1-6+deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-7010 | NO | 0.33% | `perl-base` -> `5.40.1-6+deb13u1` | Core Backend Engineering |
| **422**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-7017 | NO | 0.36% | `perl-base` -> `5.40.1-6+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53612 | NO | 0.15% | `bsdutils` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53613 | NO | 0.16% | `bsdutils` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53614 | NO | 0.13% | `bsdutils` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-76642 | NO | 0.22% | `bsdutils` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-78408 | NO | 0.24% | `bsdutils` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-78409 | NO | 0.23% | `bsdutils` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-78410 | NO | 0.2% | `bsdutils` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-27456 | NO | 0.17% | `bsdutils` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-14104 | NO | 0.22% | `bsdutils` -> `2.41.3-1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53615 | NO | 0.18% | `bsdutils` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-102473 | NO | 0.1% | `dash` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-102474 | NO | 0.11% | `dash` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-91094 | NO | 0.25% | `dpkg` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-114690 | NO | 0.2% | `gcc-14-base` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-125709 | NO | 0.28% | `gcc-14-base` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-54369 | NO | 0.15% | `libacl1` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-54371 | NO | 0.15% | `libattr1` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53612 | NO | 0.15% | `libblkid1` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53613 | NO | 0.16% | `libblkid1` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53614 | NO | 0.13% | `libblkid1` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-76642 | NO | 0.22% | `libblkid1` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-78408 | NO | 0.24% | `libblkid1` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-78409 | NO | 0.23% | `libblkid1` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-78410 | NO | 0.2% | `libblkid1` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-27456 | NO | 0.17% | `libblkid1` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-14104 | NO | 0.22% | `libblkid1` -> `2.41.3-1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53615 | NO | 0.18% | `libblkid1` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-42250 | NO | 0.13% | `libbz2-1.0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-136270 | NO | 0.25% | `libc-bin` -> `2.41-12+deb13u6` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-146838 | NO | 0.21% | `libc-bin` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-18374 | NO | 0.14% | `libc-bin` -> `2.41-12+deb13u5` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-19542 | NO | 0.23% | `libc-bin` -> `2.41-12+deb13u5` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-5435 | NO | 0.28% | `libc-bin` -> `2.41-12+deb13u5` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-6368 | NO | 0.11% | `libc-bin` -> `2.41-12+deb13u5` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-6791 | NO | 0.22% | `libc-bin` -> `2.41-12+deb13u5` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-84243 | NO | 0.29% | `libc-bin` -> `2.41-12+deb13u6` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-89092 | NO | 0.24% | `libc-bin` -> `2.41-12+deb13u5` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-95818 | NO | 0.1% | `libc-bin` -> `2.41-12+deb13u5` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-4438 | NO | 0.19% | `libc-bin` -> `2.41-12+deb13u3` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-97399 | NO | 0.28% | `libc-bin` -> `2.41-12+deb13u5` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-136270 | NO | 0.25% | `libc6` -> `2.41-12+deb13u6` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-146838 | NO | 0.21% | `libc6` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-18374 | NO | 0.14% | `libc6` -> `2.41-12+deb13u5` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-19542 | NO | 0.23% | `libc6` -> `2.41-12+deb13u5` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-5435 | NO | 0.28% | `libc6` -> `2.41-12+deb13u5` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-6368 | NO | 0.11% | `libc6` -> `2.41-12+deb13u5` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-6791 | NO | 0.22% | `libc6` -> `2.41-12+deb13u5` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-84243 | NO | 0.29% | `libc6` -> `2.41-12+deb13u6` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-89092 | NO | 0.24% | `libc6` -> `2.41-12+deb13u5` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-95818 | NO | 0.1% | `libc6` -> `2.41-12+deb13u5` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-4438 | NO | 0.19% | `libc6` -> `2.41-12+deb13u3` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-97399 | NO | 0.28% | `libc6` -> `2.41-12+deb13u5` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-114690 | NO | 0.2% | `libgcc-s1` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-125709 | NO | 0.28% | `libgcc-s1` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53612 | NO | 0.15% | `liblastlog2-2` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53613 | NO | 0.16% | `liblastlog2-2` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53614 | NO | 0.13% | `liblastlog2-2` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-76642 | NO | 0.22% | `liblastlog2-2` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-78408 | NO | 0.24% | `liblastlog2-2` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-78409 | NO | 0.23% | `liblastlog2-2` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-78410 | NO | 0.2% | `liblastlog2-2` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-27456 | NO | 0.17% | `liblastlog2-2` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-14104 | NO | 0.22% | `liblastlog2-2` -> `2.41.3-1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53615 | NO | 0.18% | `liblastlog2-2` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53612 | NO | 0.15% | `libmount1` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53613 | NO | 0.16% | `libmount1` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53614 | NO | 0.13% | `libmount1` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-76642 | NO | 0.22% | `libmount1` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-78408 | NO | 0.24% | `libmount1` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-78409 | NO | 0.23% | `libmount1` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-78410 | NO | 0.2% | `libmount1` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-27456 | NO | 0.17% | `libmount1` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-14104 | NO | 0.22% | `libmount1` -> `2.41.3-1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53615 | NO | 0.18% | `libmount1` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-6141 | NO | 0.21% | `libncursesw6` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-137898 | NO | 0.26% | `libpam-modules` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-137898 | NO | 0.26% | `libpam-modules-bin` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-137898 | NO | 0.26% | `libpam-runtime` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-137898 | NO | 0.26% | `libpam0g` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-103111 | NO | 0.27% | `libpcre2-8-0` -> `10.46-1~deb13u3` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53612 | NO | 0.15% | `libsmartcols1` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53613 | NO | 0.16% | `libsmartcols1` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53614 | NO | 0.13% | `libsmartcols1` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-76642 | NO | 0.22% | `libsmartcols1` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-78408 | NO | 0.24% | `libsmartcols1` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-78409 | NO | 0.23% | `libsmartcols1` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-78410 | NO | 0.2% | `libsmartcols1` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-27456 | NO | 0.17% | `libsmartcols1` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-14104 | NO | 0.22% | `libsmartcols1` -> `2.41.3-1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53615 | NO | 0.18% | `libsmartcols1` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-11822 | NO | 0.19% | `libsqlite3-0` -> `3.46.1-7+deb13u2` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-119379 | NO | 0.27% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-119371 | NO | 0.29% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-119372 | NO | 0.18% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-145577 | NO | 0.25% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-152923 | NO | 0.29% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-156327 | NO | 0.28% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-156330 | NO | 0.28% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-156331 | NO | 0.27% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-156333 | NO | 0.28% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-156335 | NO | 0.28% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-159447 | NO | 0.22% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-159450 | NO | 0.21% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-159453 | NO | 0.17% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-159455 | NO | 0.23% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-159458 | NO | 0.25% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-50812 | NO | 0.11% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-50813 | NO | 0.11% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-159446 | NO | 0.28% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-159452 | NO | 0.28% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-159456 | NO | 0.19% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-159460 | NO | 0.27% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-159503 | NO | 0.2% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-161338 | NO | 0.27% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-161339 | NO | 0.26% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-162305 | NO | 0.21% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-162306 | NO | 0.19% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-162307 | NO | 0.24% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-162312 | NO | 0.19% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-35190 | NO | 0.25% | `libssl3t64` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-15469 | NO | 0.22% | `libssl3t64` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-68160 | NO | 0.19% | `libssl3t64` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-69418 | NO | 0.14% | `libssl3t64` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-107493 | NO | 0.15% | `libssl3t64` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-22795 | NO | 0.18% | `libssl3t64` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-75803 | NO | 0.24% | `libssl3t64` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-107495 | NO | 0.27% | `libssl3t64` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-136763 | NO | 0.27% | `libssl3t64` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-72896 | NO | 0.25% | `libssl3t64` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-114690 | NO | 0.2% | `libstdc++6` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-125709 | NO | 0.28% | `libstdc++6` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-15059 | NO | 0.16% | `libsystemd0` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-29111 | NO | 0.14% | `libsystemd0` -> `257.13-1~deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-40225 | NO | 0.17% | `libsystemd0` -> `257.13-1~deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-4105 | NO | 0.16% | `libsystemd0` -> `257.13-1~deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-6141 | NO | 0.21% | `libtinfo6` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-15059 | NO | 0.16% | `libudev1` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-29111 | NO | 0.14% | `libudev1` -> `257.13-1~deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-40225 | NO | 0.17% | `libudev1` -> `257.13-1~deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-4105 | NO | 0.16% | `libudev1` -> `257.13-1~deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53612 | NO | 0.15% | `libuuid1` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53613 | NO | 0.16% | `libuuid1` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53614 | NO | 0.13% | `libuuid1` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-76642 | NO | 0.22% | `libuuid1` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-78408 | NO | 0.24% | `libuuid1` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-78409 | NO | 0.23% | `libuuid1` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-78410 | NO | 0.2% | `libuuid1` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-27456 | NO | 0.17% | `libuuid1` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-14104 | NO | 0.22% | `libuuid1` -> `2.41.3-1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53615 | NO | 0.18% | `libuuid1` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53612 | NO | 0.15% | `login` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53613 | NO | 0.16% | `login` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53614 | NO | 0.13% | `login` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-76642 | NO | 0.22% | `login` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-78408 | NO | 0.24% | `login` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-78409 | NO | 0.23% | `login` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-78410 | NO | 0.2% | `login` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-27456 | NO | 0.17% | `login` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-14104 | NO | 0.22% | `login` -> `2.41.3-1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53615 | NO | 0.18% | `login` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53612 | NO | 0.15% | `mount` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53613 | NO | 0.16% | `mount` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53614 | NO | 0.13% | `mount` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-76642 | NO | 0.22% | `mount` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-78408 | NO | 0.24% | `mount` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-78409 | NO | 0.23% | `mount` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-78410 | NO | 0.2% | `mount` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-27456 | NO | 0.17% | `mount` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-14104 | NO | 0.22% | `mount` -> `2.41.3-1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53615 | NO | 0.18% | `mount` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-6141 | NO | 0.21% | `ncurses-base` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-6141 | NO | 0.21% | `ncurses-bin` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-35190 | NO | 0.25% | `openssl` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-15469 | NO | 0.22% | `openssl` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-68160 | NO | 0.19% | `openssl` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-69418 | NO | 0.14% | `openssl` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-107493 | NO | 0.15% | `openssl` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-22795 | NO | 0.18% | `openssl` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-75803 | NO | 0.24% | `openssl` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-107495 | NO | 0.27% | `openssl` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-136763 | NO | 0.27% | `openssl` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-72896 | NO | 0.25% | `openssl` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-35190 | NO | 0.25% | `openssl-provider-legacy` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-15469 | NO | 0.22% | `openssl-provider-legacy` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-68160 | NO | 0.19% | `openssl-provider-legacy` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-69418 | NO | 0.14% | `openssl-provider-legacy` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-107493 | NO | 0.15% | `openssl-provider-legacy` -> `3.5.10-1~deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-22795 | NO | 0.18% | `openssl-provider-legacy` -> `3.5.4-1~deb13u2` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-75803 | NO | 0.24% | `openssl-provider-legacy` -> `3.5.7-1~deb13u2` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-107495 | NO | 0.27% | `openssl-provider-legacy` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-136763 | NO | 0.27% | `openssl-provider-legacy` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-72896 | NO | 0.25% | `openssl-provider-legacy` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-15649 | NO | 0.18% | `perl-base` -> `5.40.1-6+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-139841 | NO | 0.15% | `perl-base` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-139842 | NO | 0.23% | `perl-base` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-139843 | NO | 0.19% | `perl-base` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-139845 | NO | 0.16% | `perl-base` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-15534 | NO | 0.16% | `perl-base` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-48961 | NO | 0.27% | `perl-base` -> `5.40.1-6+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-5958 | NO | 0.16% | `sed` -> `4.9-2+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-18477 | NO | 0.11% | `tar` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-18508 | NO | 0.19% | `tar` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53612 | NO | 0.15% | `util-linux` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53613 | NO | 0.16% | `util-linux` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53614 | NO | 0.13% | `util-linux` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-76642 | NO | 0.22% | `util-linux` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-78408 | NO | 0.24% | `util-linux` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-78409 | NO | 0.23% | `util-linux` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-78410 | NO | 0.2% | `util-linux` -> `No patch yet` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-27456 | NO | 0.17% | `util-linux` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2025-14104 | NO | 0.22% | `util-linux` -> `2.41.3-1` | Core Backend Engineering |
| **421**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-53615 | NO | 0.18% | `util-linux` -> `2.41.5-0+deb13u1` | Core Backend Engineering |
| **420**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-54370 | NO | 0.09% | `libacl1` -> `No patch yet` | Core Backend Engineering |
| **420**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-86805 | NO | 0.09% | `libc-bin` -> `2.41-12+deb13u5` | Core Backend Engineering |
| **420**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-86805 | NO | 0.09% | `libc6` -> `2.41-12+deb13u5` | Core Backend Engineering |
| **420**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-16742 | NO | 0.06% | `libsystemd0` -> `No patch yet` | Core Backend Engineering |
| **420**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-40226 | NO | 0.08% | `libsystemd0` -> `257.13-1~deb13u1` | Core Backend Engineering |
| **420**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-16742 | NO | 0.06% | `libudev1` -> `No patch yet` | Core Backend Engineering |
| **420**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-40226 | NO | 0.08% | `libudev1` -> `257.13-1~deb13u1` | Core Backend Engineering |
| **397**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2017-18018 | NO | 0.35% | `coreutils` -> `No patch yet` | Core Backend Engineering |
| **395**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-41991 | NO | 0.12% | `gzip` -> `1.13-1+deb13u1` | Core Backend Engineering |
| **370**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2021-45346 | NO | 1.7% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **317**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2011-3374 | NO | 1.19% | `apt` -> `No patch yet` | Core Backend Engineering |
| **317**/1000 | P3 - MEDIUM (30 Days) | 2027-01-29 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2011-3374 | NO | 1.19% | `libapt-pkg7.0` -> `No patch yet` | Core Backend Engineering |
| **280**/1000 | P4 - LOW / DEFER (90 Days) | 2027-03-30 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2011-4116 | NO | 0.52% | `perl-base` -> `No patch yet` | Core Backend Engineering |
| **278**/1000 | P4 - LOW / DEFER (90 Days) | 2027-03-30 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-89162 | NO | 0.16% | `libpcre2-8-0` -> `10.46-1~deb13u2` | Core Backend Engineering |
| **278**/1000 | P4 - LOW / DEFER (90 Days) | 2027-03-30 | python:3.9-slim (debian 13.1) (internet-facing) | CVE-2026-119377 | NO | 0.16% | `libsqlite3-0` -> `No patch yet` | Core Backend Engineering |
| **209**/1000 | P4 - LOW / DEFER (90 Days) | 2027-03-30 | Python (isolated-internal) | CVE-2026-13346 | NO | 0.29% | `pip` -> `26.2.0` | Unassigned |
| **177**/1000 | P4 - LOW / DEFER (90 Days) | 2027-03-30 | Python (isolated-internal) | CVE-2026-8643 | NO | 0.33% | `pip` -> `26.1.2` | Unassigned |
| **177**/1000 | P4 - LOW / DEFER (90 Days) | 2027-03-30 | Python (isolated-internal) | CVE-2026-24049 | NO | 0.38% | `wheel` -> `0.46.2` | Unassigned |
| **177**/1000 | P4 - LOW / DEFER (90 Days) | 2027-03-30 | Python (isolated-internal) | CVE-2026-24049 | NO | 0.38% | `wheel` -> `0.46.2` | Unassigned |
| **162**/1000 | P4 - LOW / DEFER (90 Days) | 2027-03-30 | Python (isolated-internal) | GHSA-xmj3-9gf7-h52w | NO | 1.0% | `setuptools` -> `84.1.0` | Unassigned |
| **161**/1000 | P4 - LOW / DEFER (90 Days) | 2027-03-30 | Python (isolated-internal) | CVE-2026-23949 | NO | 0.68% | `jaraco.context` -> `6.1.0` | Unassigned |
| **161**/1000 | P4 - LOW / DEFER (90 Days) | 2027-03-30 | Python (isolated-internal) | CVE-2025-8869 | NO | 0.63% | `pip` -> `25.3` | Unassigned |
| **161**/1000 | P4 - LOW / DEFER (90 Days) | 2027-03-30 | Python (isolated-internal) | CVE-2026-1703 | NO | 0.44% | `pip` -> `26.0` | Unassigned |
| **161**/1000 | P4 - LOW / DEFER (90 Days) | 2027-03-30 | Python (isolated-internal) | CVE-2026-59890 | NO | 0.53% | `setuptools` -> `83.0.0` | Unassigned |
| **160**/1000 | P4 - LOW / DEFER (90 Days) | 2027-03-30 | Python (isolated-internal) | CVE-2026-3219 | NO | 0.15% | `pip` -> `26.1` | Unassigned |
| **160**/1000 | P4 - LOW / DEFER (90 Days) | 2027-03-30 | Python (isolated-internal) | CVE-2026-6357 | NO | 0.14% | `pip` -> `26.1` | Unassigned |
| **107**/1000 | P4 - LOW / DEFER (90 Days) | 2027-03-30 | Python (isolated-internal) | CVE-2023-5752 | NO | 0.5% | `pip` -> `23.3` | Unassigned |