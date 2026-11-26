# Scanner expectations and verification notes

This file records the intended fixture design, not fabricated scan output.

- Trivy's Dockerfile check `DS-0002` is the planned HIGH item (missing non-root
  `USER` instruction).
- Trivy's Dockerfile check `DS-0026` is the planned LOW item (missing
  `HEALTHCHECK` instruction).
- Semgrep custom rule `devguard.python.sql-string-interpolation` is the planned
  MEDIUM code finding.
- Semgrep custom rule `devguard.flask.debug-enabled` is a LOW code finding.
- Gitleaks custom rule `devguard-demo-token` catches the synthetic token.

Trivy check identifiers and severities are maintained by its checks bundle.
Confirm them with the installed Trivy version before using the fixture in a
graded demonstration. Do not use `--ignore-unfixed` or severity filters that
hide findings in the evidence run.
