# hello-world-cicd

A minimal test project verifying a full local-to-CI/CD loop: Python script,
pytest test, Docker build, and a GitHub Actions pipeline that runs the test
suite before building the Docker image.

## Run locally

    python3 -m venv .venv
    .venv/bin/pip install -r requirements.txt
    .venv/bin/pytest -v
    .venv/bin/python hello.py

## Run with Docker

    docker build -t hello-world-cicd .
    docker run --rm hello-world-cicd

## CI

On every push or PR to `main`, GitHub Actions runs the test suite and then
builds the Docker image. See `.github/workflows/ci.yml`.
