# Webify Hello World Design

## Purpose

Turn the existing CLI hello-world script into the simplest possible webpage,
as a base for further iterative changes. This is a follow-on change to the
original `hello-world-cicd` project (see
`2026-07-26-hello-world-cicd-design.md`).

## Scope

Minimal: a single Flask route (`/`) returning the plain-text greeting "Hello,
World!". No HTML styling, no templates, no additional routes. The existing
`get_greeting()` function is reused as-is inside the new route. Logic and
web-serving stay in one file (`hello.py`) — not split into separate modules,
since there's currently only one responsibility to separate when a second
one appears (e.g. more routes), that's the point to split.

Out of scope for this change: styling, additional pages, running/curling
the container inside CI (build-only verification remains sufficient for
now).

## Changes

**`hello.py`** — adds a Flask `app` with one route:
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
`host="0.0.0.0"` is required so the server is reachable from outside the
Docker container (not just from inside it).

**`requirements.txt`** — adds `flask`:
```
pytest
flask
```

**`test_hello.py`** — switches from calling `get_greeting()` directly to
testing the route via Flask's test client:
```python
from hello import app

def test_index_route():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert response.data == b"Hello, World!"
```

**`Dockerfile`** — adds `EXPOSE 5000` (documentation only; doesn't itself
publish the port):
```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY hello.py test_hello.py .
EXPOSE 5000
CMD ["python", "hello.py"]
```

**`README.md`** — update run instructions to reflect the server no longer
exiting immediately, and the new port mapping needed:
```bash
docker run --rm -p 5000:5000 hello-world-cicd
```
then visit `http://localhost:5000`.

## Behavior change

Previously `docker run --rm hello-world-cicd` printed a line and exited.
Now the container runs a persistent server; it must be stopped manually
(Ctrl+C) or the `--rm` container removed after stopping. Running it now
requires `-p 5000:5000` to publish the port to the host.

## CI impact

None. `.github/workflows/ci.yml` is unchanged — it still runs `pytest -v`
(now exercising the route via Flask's test client, no real network needed)
followed by `docker build`.

## Out of scope (future iterations)

- HTML styling / templates
- Additional routes/pages
- Running the built container and curling it as part of CI verification
