# Webify Hello World Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Turn the existing CLI `hello.py` script into a minimal Flask webpage serving "Hello, World!" on `/`, update the Dockerfile/tests/README accordingly, and confirm it still works locally, in Docker, and on GitHub Actions CI.

**Architecture:** `hello.py` gains a Flask `app` object with one route reusing the existing `get_greeting()` function. `test_hello.py` switches to testing that route via Flask's test client. Dockerfile adds `EXPOSE 5000`. No new files, no CI changes.

**Tech Stack:** Python 3.13 (local venv) / 3.12 (Docker), Flask, pytest, Docker.

**Project root:** `/Users/diego.centeno/Library/CloudStorage/OneDrive-Personal/Claude_Projects/Hellow_world` (existing repo, working directly on `main`, remote `origin` already set up and pushed).

---

### Task 1: Add Flask dependency

**Files:**
- Modify: `requirements.txt`

- [ ] **Step 1: Add flask to requirements.txt**

```
pytest
flask
```

- [ ] **Step 2: Install into local venv**

Run: `.venv/bin/pip install -r requirements.txt`
Expected: output ending with `Successfully installed flask-<version> ...` (plus flask's own dependencies like Werkzeug, Jinja2, click, itsdangerous, blinker)

- [ ] **Step 3: Commit**

```bash
git add requirements.txt
git commit -m "Add flask dependency"
```

---

### Task 2: Convert hello.py to a Flask app (TDD)

**Files:**
- Modify: `test_hello.py`
- Modify: `hello.py`

- [ ] **Step 1: Rewrite the test to exercise the route instead of the bare function**

`test_hello.py`:
```python
from hello import app

def test_index_route():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert response.data == b"Hello, World!"
```

- [ ] **Step 2: Run the test to verify it fails**

Run: `.venv/bin/pytest test_hello.py -v`
Expected: FAIL — `ImportError: cannot import name 'app' from 'hello'`

- [ ] **Step 3: Rewrite hello.py as a Flask app**

```python
from flask import Flask

app = Flask(__name__)

def get_greeting():
    return "Hello, World!"

@app.route("/")
def index():
    return get_greeting()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
```

- [ ] **Step 4: Run the test to verify it passes**

Run: `.venv/bin/pytest test_hello.py -v`
Expected: `test_hello.py::test_index_route PASSED`

- [ ] **Step 5: Manually verify the server runs locally**

Run in background: `.venv/bin/python hello.py &`
Then: `curl -s http://localhost:5000`
Expected: `Hello, World!`
Then stop it: `kill %1` (or find and kill the process on port 5000)

- [ ] **Step 6: Commit**

```bash
git add hello.py test_hello.py
git commit -m "Convert hello world script into a Flask webpage"
```

---

### Task 3: Update Dockerfile and verify in Docker

**Files:**
- Modify: `Dockerfile`

- [ ] **Step 1: Add EXPOSE to the Dockerfile**

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY hello.py test_hello.py .
EXPOSE 5000
CMD ["python", "hello.py"]
```

- [ ] **Step 2: Rebuild the image**

Run: `docker build -t hello-world-cicd .`
Expected: build completes successfully.

- [ ] **Step 3: Run it detached with the port published**

Run: `docker run --rm -d -p 5000:5000 --name hello-web hello-world-cicd`
Expected: prints a container ID.

- [ ] **Step 4: Verify it responds**

Run: `curl -s http://localhost:5000`
Expected: `Hello, World!`

- [ ] **Step 5: Stop the container**

Run: `docker stop hello-web`
Expected: prints `hello-web`

- [ ] **Step 6: Commit**

```bash
git add Dockerfile
git commit -m "Expose port 5000 in Dockerfile for the web server"
```

---

### Task 4: Update README

**Files:**
- Modify: `README.md`

- [ ] **Step 1: Update the "Run locally" and "Run with Docker" sections**

Replace the existing `README.md` content with:
```markdown
# hello-world-cicd

A minimal test project verifying a full local-to-CI/CD loop: a Python/Flask
webpage, pytest test, Docker build, and a GitHub Actions pipeline that runs
the test suite before building the Docker image.

## Run locally

    python3 -m venv .venv
    .venv/bin/pip install -r requirements.txt
    .venv/bin/pytest -v
    .venv/bin/python hello.py

Then visit http://localhost:5000

## Run with Docker

    docker build -t hello-world-cicd .
    docker run --rm -p 5000:5000 hello-world-cicd

Then visit http://localhost:5000

## CI

On every push or PR to `main`, GitHub Actions runs the test suite and then
builds the Docker image. See `.github/workflows/ci.yml`.
```

- [ ] **Step 2: Commit**

```bash
git add README.md
git commit -m "Update README for webpage version"
```

---

### Task 5: Push and verify CI

**Files:** none (verification task)

- [ ] **Step 1: Push to GitHub**

Run: `git push`
Expected: pushes all new commits to `origin/main`.

- [ ] **Step 2: Poll the Actions API until the run completes**

Run:
```bash
sleep 8
curl -s https://api.github.com/repos/centenod/hello-world-cicd/actions/runs | python3 -c "
import json,sys
d=json.load(sys.stdin)
r=d['workflow_runs'][0]
print(r['name'], '-', r['status'], '-', r.get('conclusion'), '-', r['html_url'])
"
```
Expected: `CI - completed - success - <url>`. If `status` is not yet `completed`, wait a few seconds and re-run.
