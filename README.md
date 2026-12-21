# devops-starter-demo

A minimal containerized Flask application with an automated GitHub Actions CI build and `/health` smoke test.

[![Docker CI](https://github.com/Nurulluha/devops-starter-demo/actions/workflows/ci.yml/badge.svg)](https://github.com/Nurulluha/devops-starter-demo/actions/workflows/ci.yml)

## Run Locally

```bash
docker build -t devops-starter-demo .
docker run -p 127.0.0.1:5000:5000 devops-starter-demo
