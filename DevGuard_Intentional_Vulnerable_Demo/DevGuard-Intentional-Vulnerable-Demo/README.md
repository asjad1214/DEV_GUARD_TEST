# DevGuard Intentional Vulnerability Fixture

**WARNING: This repository is intentionally vulnerable. LOCAL SCANNER LAB ONLY.**
Do not deploy it, expose it to a network, or use real credentials. The token-like
string in `app.py` is synthetic test data and is not a usable credential.

This small Flask/SQLite project is designed to provide a controlled baseline for
testing Semgrep, Trivy, and Gitleaks together. It intentionally contains one
planned HIGH issue, one MEDIUM issue, and several LOW/info issues. Scanner
versions and rule databases can change, so the expected counts below are targets,
not a guarantee. Verify the actual reports before using this as a DevGuard demo.

## Intended findings

| Tool | Finding | Intended severity | Next action |
|---|---|---:|---|
| Trivy config | Docker image has no non-root `USER` (`DS-0002`) | HIGH | Fix in the next commit |
| Semgrep | SQL query assembled using string interpolation | MEDIUM | Leave for a later remediation commit |
| Trivy config | Dockerfile has no `HEALTHCHECK` (`DS-0026`) | LOW | Optional hardening |
| Semgrep | Flask debug mode enabled | LOW | Optional hardening |
| Gitleaks | Synthetic GitHub-style token fixture | Informational secret finding | Remove/replace after baseline scan |

Gitleaks does not assign the same LOW/MEDIUM/HIGH severity taxonomy as Semgrep
and Trivy. Treat the token as a secret-detection event, not as a severity count.

## Run locally

Use Python 3.10+.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

The app binds only to `127.0.0.1:5000`.

## Scanner commands

Run from the repository root:

```bash
semgrep scan --config .semgrep.yml .
trivy config --severity LOW,MEDIUM,HIGH .
gitleaks git --config .gitleaks.toml .
```

For a DevGuard integration run, configure each scanner to scan this repository
using its normal supported command and preserve the raw reports. Do not assume
that a missing report means a clean scan.

## Baseline then remediation commit

1. Create a new private or public GitHub repository and push this baseline.
2. Run DevGuard against the pushed commit and save the complete reports.
3. In the next commit, fix only the HIGH Trivy finding by adding a dedicated
   non-root user and switching to it in the Dockerfile.
4. Push that commit and scan again. Confirm `DS-0002` disappears while the
   other intentionally planted findings remain.
5. Do not claim a finding was fixed until the second scan proves it.

## Scope and safety

This is a deliberately insecure teaching fixture, not production software.
The Terraform/cloud infrastructure is not included; no cloud resources are
created. No real API keys, passwords, or customer data are present.
