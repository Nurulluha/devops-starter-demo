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