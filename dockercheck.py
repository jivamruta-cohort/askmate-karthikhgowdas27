"""Check your Dockerfile, line by line, the way a reviewer would. No Docker needed on your laptop."""

from pathlib import Path

NEEDED = [
    ("FROM python:3.12-slim", "start FROM a small Python image: python:3.12-slim"),
    ("WORKDIR /app", "set WORKDIR /app, the folder your app lives in"),
    ("COPY requirements.txt .", "COPY requirements.txt . on its own, before the code, so installs are cached"),
    ("RUN pip install --no-cache-dir -r requirements.txt", "RUN pip install --no-cache-dir -r requirements.txt"),
    ("COPY . .", "COPY . . to copy your code in, after the install"),
    ("USER ", "switch to a USER that is not root, so a break-in cannot take over the container"),
    ("CMD ", "end with a CMD that starts uvicorn on 0.0.0.0 and the $PORT Render gives"),
]


def problems(path="Dockerfile"):
    """What is missing or in the wrong order, in plain words. An empty list means it is right."""
    lines = [line.strip() for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip() and not line.startswith("#")]
    found, out, at = [], [], -1
    for want, why in NEEDED:
        where = next((i for i, line in enumerate(lines) if line.startswith(want)), -1)
        if where < 0:
            out.append(f"missing: {why}")
        elif where < at:
            out.append(f"in the wrong order: {want.strip()} must come later")
        at = max(at, where)
        found.append(where)
    cmd = next((line for line in lines if line.startswith("CMD ")), "")
    if cmd and not ("uvicorn main:app" in cmd and "0.0.0.0" in cmd and "PORT" in cmd):
        out.append("CMD must run uvicorn main:app on --host 0.0.0.0 and --port ${PORT:-8000}")
    if any(line.startswith("USER root") for line in lines):
        out.append("USER must not be root")
    return out
