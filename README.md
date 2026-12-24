![Cloud Backup Resilience Scorer banner](assets/banner.png)

# Cloud Backup Resilience Scorer

Scores cloud backup resilience: enablement, encryption, cross-region copies, immutability, retention and how recently a restore was actually tested. Untested backups are flagged, not trusted.

![Cyber Legends logo](assets/cyber-legends-logo.png)

**Cyber Legends** - Imagin The Possibility - https://cyberlegends.org - info@cyberlegends.org
Author: Sajid Hussain Raza, Co-founder and Director, Cyber Legends, Lahore.
Domain: Cloud Security | Topics: `cloud-security` `backup` `disaster-recovery` `ransomware-resilience` `python`

## Sample output chart

![Sample chart](assets/chart.png)

## Checks

| ID | Severity | Finding |
|---|---|---|
| BKP-01 | critical | Backups are not enabled |
| BKP-02 | high | Backups are not immutable |
| BKP-03 | medium | No cross-region copy |
| BKP-04 | high | Backups are not encrypted |
| BKP-05 | high | Restore not tested in 90 days |
| BKP-06 | medium | Backup retention under 35 days |

Risk score per item: critical 40, high 25, medium 12, low 5, capped at 100.
Grades: critical (70+), high (40+), medium (15+), low (1+), clean (0).

## Quick start

No dependencies. Python 3.9+.

```bash
git clone https://github.com/sajidhussainraza/cloud-backup-resilience-scorer.git
cd cloud-backup-resilience-scorer
python3 src/cloud_backup_resilience_scorer/cli.py --demo
python3 src/cloud_backup_resilience_scorer/cli.py examples/sample.json --output report.json
```

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## Input format

A JSON list of items, each an object with an `id` plus the fields the checks
read. See `examples/sample.json` (one clean item, one risky item). Use
sanitized exports only - never real secrets or credentials.

## Standards mapping

- **CIS Benchmarks (AWS/Azure/GCP)** - Configuration checks modelled here
- **ISO/IEC 27001:2022 A.8.9** - Configuration management
- **NIST SP 800-53** - Control families mapped in docs/standards-mapping.md
- **CSA Cloud Controls Matrix** - Cloud control domains

Full table: [docs/standards-mapping.md](docs/standards-mapping.md)

## Why this exists

Security, GRC and audit teams repeat this analysis in spreadsheets before
every assessment. This tool makes it repeatable, testable and
evidence-friendly: same input, same output, every time.

## Responsible use

Use only on systems and data you own or are authorized to assess. Outputs
support professional judgement; they do not replace a certified auditor,
assessor or legal advice.

## License

MIT - see [LICENSE](LICENSE). Security reports: [SECURITY.md](SECURITY.md).
