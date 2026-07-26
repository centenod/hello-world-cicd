# Hello World CI/CD Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a minimal Python "hello world" app with a real unit test, containerize it with Docker, and stand up a GitHub Actions pipeline that runs the test suite and then builds the Docker image on every push — proving the full local-to-CI/CD loop end to end.

**Architecture:** A single `get_greeting()` function in `hello.py`, tested via `test_hello.py` with pytest. Packaged into a `python:3.12-slim` Docker image. A GitHub Actions workflow mirrors the local test-then-build sequence on `ubuntu-latest`, so a failing test blocks the Docker build exactly like locally.

**Tech Stack:** Python 3.13 (local dev, via `venv`) / Python 3.12 (Docker image), pytest, Docker, GitHub Actions, GitHub CLI (`gh`).

**Project root:** `/Users/diego.centeno/Library/CloudStorage/OneDrive-Personal/Claude_Projects/Hellow_world` (already a git repo with one commit: the design spec at `docs/superpowers/specs/2026-07-26-hello-world-cicd-design.md`).

---

### Task 1: Project setup — .gitignore, requirements, local venv

**Files:**
- Create: `.gitignore`
- Create: `requirements.txt`

- [ ] **Step 1: Create `.gitignore`**

```
.venv/
__pycache__/
*.pyc
.pytest_cache/
.DS_Store
```

- [ ] **Step 2: Create `requirements.txt`**

```
pytest
```

- [ ] **Step 3: Create a local virtual environment**

Run: `python3 -m venv .venv`
Expected: no output, creates a `.venv/` directory.

- [ ] **Step 4: Install dependencies**

Run: `.venv/bin/pip install -r requirements.txt`
Expected: output ending with `Successfully installed pytest-<version> ...`

- [ ] **Step 5: Verify pytest is available**

Run: `.venv/bin/pytest --version`
Expected: `pytest <version>`

- [ ] **Step 6: Commit**

```bash
git add .gitignore requirements.txt
git commit -m "Add project setup: .gitignore and requirements.txt"
```

---

### Task 2: Hello World script with test (TDD)

**Files:**
- Create: `test_hello.py`
- Create: `hello.py`

- [ ] **Step 1: Write the failing test**

`test_hello.py`:
```python
from hello import get_greeting

def test_greeting():
    assert get_greeting() == "Hello, World!"
```

- [ ] **Step 2: Run the test to verify it fails**

Run: `.venv/bin/pytest test_hello.py -v`
Expected: FAIL with `ModuleNotFoundError: No module named 'hello'`

- [ ] **Step 3: Write the minimal implementation**

`hello.py`:
```python
def get_greeting():
    return "Hello, World!"

if __name__ == "__main__":
    print(get_greeting())
```

- [ ] **Step 4: Run the test to verify it passes**

Run: `.venv/bin/pytest test_hello.py -v`
Expected: `test_hello.py::test_greeting PASSED`

- [ ] **Step 5: Verify the script runs standalone**

Run: `.venv/bin/python hello.py`
Expected: `Hello, World!`

- [ ] **Step 6: Commit**

```bash
git add hello.py test_hello.py
git commit -m "Add hello world script with passing test"
```

---

### Task 3: Dockerfile — build and run locally

**Files:**
- Create: `Dockerfile`

- [ ] **Step 1: Write the Dockerfile**

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY hello.py test_hello.py .
CMD ["python", "hello.py"]
```

- [ ] **Step 2: Build the image**

Run: `docker build -t hello-world-cicd .`
Expected: build completes, last line similar to `=> => naming to docker.io/library/hello-world-cicd:latest`

- [ ] **Step 3: Run the container**

Run: `docker run --rm hello-world-cicd`
Expected: `Hello, World!`

- [ ] **Step 4: Commit**

```bash
git add Dockerfile
git commit -m "Add Dockerfile for hello world app"
```

---

### Task 4: GitHub Actions workflow

**Files:**
- Create: `.github/workflows/ci.yml`

- [ ] **Step 1: Create the workflow file**

```yaml
name: CI

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test-and-build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      - name: Install dependencies
        run: pip install -r requirements.txt

      - name: Run tests
        run: pytest -v

      - name: Build Docker image
        run: docker build -t hello-world-cicd:${{ github.sha }} .
```

- [ ] **Step 2: Commit**

```bash
git add .github/workflows/ci.yml
git commit -m "Add GitHub Actions CI workflow"
```

(This workflow can't be run locally — it will be verified in Task 7 after pushing to GitHub.)

---

### Task 5: README

**Files:**
- Create: `README.md`

- [ ] **Step 1: Write the README**

```markdown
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
```

- [ ] **Step 2: Commit**

```bash
git add README.md
git commit -m "Add README"
```

---

### Task 6: Create GitHub repo and push

**Files:** none (tooling/setup task)

- [ ] **Step 1: Install GitHub CLI**

Run: `brew install gh`
Expected: installs successfully; verify with `gh --version` which should print a version string.

- [ ] **Step 2: Authenticate (manual, interactive — cannot be automated)**

This step requires the human operator (not the executing agent) to run and complete an interactive login, since it opens a browser/device-code flow.

Ask the user to run:
```bash
gh auth login
```
and follow the prompts (choose GitHub.com, HTTPS, authenticate via browser). Do not proceed to Step 3 until the user confirms this is done. Verify with:

Run: `gh auth status`
Expected: output containing `Logged in to github.com`

- [ ] **Step 3: Create the repo and push**

Run: `gh repo create hello-world-cicd --public --source=. --push`
Expected: output ending with something like `✓ Created repository <user>/hello-world-cicd on github.com` and a push confirmation.

- [ ] **Step 4: Verify the remote**

Run: `git remote -v`
Expected: `origin` pointing to `https://github.com/<user>/hello-world-cicd.git` (fetch and push)

---

### Task 7: Verify the Actions run

**Files:** none (verification task)

- [ ] **Step 1: List the latest workflow run**

Run: `gh run list --limit 1`
Expected: one row showing the `CI` workflow, initially `in_progress` or `queued`.

- [ ] **Step 2: Watch it to completion**

Run: `gh run watch`
Expected: live status updates, ending in success for both the `Run tests` and `Build Docker image` steps.

- [ ] **Step 3: Confirm success**

Run: `gh run list --limit 1 --json conclusion --jq '.[0].conclusion'`
Expected: `success`
