#!/usr/bin/env sh
# Windows is the verified environment. This POSIX convenience script is unverified.
set -eu
cd "$(dirname "$0")/.."
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-lock.txt
.venv/bin/python scripts/init_local.py
.venv/bin/python manage.py migrate --noinput
.venv/bin/python manage.py check
