# Security Policy — THAWATCH.SOFTW™ Projects (T-SoftW)

## Supported Versions
| Version Line | Status |
| :--- | :--- |
| `2027.x` | Active support |
| `2026.x` | Maintenance / security updates |
| `<= 2025.x` | End of life (EOL) |

## Reporting a Vulnerability
- Disclosure metadata: `https://thawatchlover.is-a.dev/.well-known/security.txt`
- PGP public key: `https://thawatchlover.is-a.dev/.well-known/pgp-key.txt`
- Contact: `watkungg@gmail.com`

## Verification & Release Integrity
- Static & dependency checks: align documented SAST/DAST/SCA tools with active CI steps (avoid `continue-on-error: true` on blocking gates).
- Artifact integrity: verify ownership headers (`scripts/verify-ownership.mjs`), SBOMs, checksums (`ARCHIVE_SHA256SUMS.txt`), and signatures (`SHA256SUMS.txt.sig`) before publishing.
