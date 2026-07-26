# Hello World CI/CD Design

## Purpose

A learning/test project to verify Claude Code can drive a full local-to-CI/CD
loop end to end: create files, write and run tests, build a Docker image
locally, commit, create a GitHub repo, push, and watch GitHub Actions run the
same test-and-build steps in a clean environment.

## Scope

Minimal but real: a Python script with an actual unit test (not just a
`print` statement), a Dockerfile that builds it, and a GitHub Actions
workflow that runs the test suite before building the Docker image — so a
failing test blocks the build, same as a real pipeline. No image registry
push, no linting, no build matrix. Those are natural next iterations once
this loop is confirmed working.

## File layout

```
hello-world-cicd/
├── hello.py
├── test_hello.py
├── Dockerfile
├── requirements.txt
├── .github/workflows/ci.yml
├── docs/superpowers/specs/2026-07-26-hello-world-cicd-design.md
└── README.md
```

## Components

**`hello.py`** — exposes `get_greeting()` returning `"Hello, World!"`, printed
from `__main__`. Logic is in a function (not a bare `print`) so it's
testable via import rather than by capturing stdout.

**`test_hello.py`** — one `pytest` test asserting `get_greeting()` returns the
expected string.

**`requirements.txt`** — `pytest` only.

**`Dockerfile`** — `python:3.12-slim` base, installs `requirements.txt`,
copies `hello.py` and `test_hello.py`, `CMD ["python", "hello.py"]`.

**`.github/workflows/ci.yml`** — triggers on push/PR to `main`, runs on
`ubuntu-latest` (GitHub's standard free Linux runner — no reason to use
macOS/Windows runners for a pure Python/Docker workflow). Steps: checkout,
setup Python 3.12, install deps, run `pytest -v`, then `docker build`. Test
failure stops the job before the Docker build step runs.

## Local workflow (before pushing)

```bash
docker build -t hello-world-cicd .
docker run --rm hello-world-cicd
```
Expected output: `Hello, World!`

## Git / GitHub setup

1. `git init`, first commit (this spec)
2. Install `gh` CLI via Homebrew
3. `gh auth login` — interactive, done by the user
4. `gh repo create hello-world-cicd --public --source=. --push`
5. Confirm the Actions run appears and passes on github.com

## Out of scope (future iterations)

- Pushing the built image to a registry (Docker Hub / GHCR)
- Linting, coverage reporting, build matrix
- Any non-`main` branch / PR-based workflow beyond triggering on PRs
