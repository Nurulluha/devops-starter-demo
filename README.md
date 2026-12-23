# devops-starter-demo

A minimal containerized Flask application with an automated GitHub Actions CI build, Trivy vulnerability scan, and `/health` smoke test.

[![Docker CI](https://github.com/Nurulluha/devops-starter-demo/actions/workflows/ci.yml/badge.svg)](https://github.com/Nurulluha/devops-starter-demo/actions/workflows/ci.yml)

## Run with Prometheus Monitoring

```bash
docker build -t devops-starter-demo .
docker compose up --build -d
docker run -p 127.0.0.1:5000:5000 devops-starter-demo
```

- Home: `http://localhost:5000`
- Health check: `http://localhost:5000/health` → `{"status":"ok"}`

## Security & Hardening

- **Production WSGI server:** Runs Flask behind pinned Gunicorn workers instead of the development server.
- **Least privilege:** Executes as a dedicated non-root system user (`appuser`) verified in CI (`UID != 0`).
- **Localhost binding:** Binds published ports to `127.0.0.1` by default to avoid LAN exposure.
- **Supply-chain & CVE checks:** Pinned dependencies (`requirements.txt`), least-privilege workflow permissions (`contents: read`), and automated Trivy scanning for fixable `HIGH`/`CRITICAL` vulnerabilities on every push and pull request.
## Author & AI-Assisted Development

Maintained by **Luha** ([@Nurulluha](https://github.com/Nurulluha)) — original repository: [`Nurulluha/devops-starter-demo`](https://github.com/Nurulluha/devops-starter-demo).

AI assistance was used for brainstorming, boilerplate drafting, and troubleshooting during setup. Every command, configuration, and security check was reviewed, executed, and verified locally and in GitHub Actions CI before merging:
- Switched Gunicorn to `--worker-class gthread --workers 1 --threads 4` so in-memory Prometheus counters stay consistent instead of splitting across forked worker processes.
- Scoped metric labels to Flask route templates (`request.url_rule.rule` / `not_found`) and skipped counting `/metrics` scrapes to avoid high-cardinality and self-inflated metrics.
- Verified `127.0.0.1` localhost port bindings, non-root `appuser` execution, Trivy scan results, live Prometheus target health (`UP`), and clean `docker compose down` teardown.

© 2026 Luha. If you reference or adapt this project, please credit the original author and repository.
