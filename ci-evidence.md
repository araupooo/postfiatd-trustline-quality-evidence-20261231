# CI evidence

- `generate-evidence` (evidence.yml, dispatch): harness logs, clean-copy byte compare, bash pin verify, MANIFEST.sha256, tamper check log, commits logs+manifest.
- `verify-evidence` (verify.yml, push+dispatch): manifest guard, harness byte-compare, sha256sum -c, pin verify, tamper abort check.
- `tamper-abort-expected-failure` (tamper.yml, dispatch only): appends to harness.py then sha256sum -c; EXPECTED TO FAIL (red).

Hosted outcomes are in Actions tab; no run claimed beyond what Actions shows.
