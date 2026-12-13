# Continuity Studio project instructions

Read [status](STATUS.md) and the [README](README.md) before resuming. Use the existing [architecture](docs/ARCHITECTURE.md) for boundaries and the [roadmap](docs/ROADMAP.md) for future work.

- From the checkout root run `python -B -m unittest discover -s Tests -v`. Report the actual count, failures and skips. Open `GUI/index.html` offline for a file-only smoke test. The fictional preview must offer three modes and must never start a local capture.
- Keep the public preview runnable without private engines. Never stage the backend, local workspace index, approvals, test profiles, logs, archives, credentials or recovery data. Inspect exact staged paths and bytes before publication.
- Use disposable repositories for destructive cases. Keep real history, reviewed files, approval gates and edited reports intact. A process exit alone cannot establish complete coverage.
- Use [test provenance](docs/TEST-PROVENANCE.md) for dated evidence and [release checks](docs/RELEASING.md) for packaging. Record verified user-facing changes in the [changelog](CHANGELOG.md). Update the current checkpoint when pausing. Deployment and publication each need explicit approval.
