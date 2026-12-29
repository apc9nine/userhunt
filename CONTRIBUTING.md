# Contributing to userhunt

Thanks for taking a look! Small, focused changes are easiest to review.

## Quick start

```bash
git clone https://github.com/apc9nine/userhunt
cd userhunt
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest
```

## Ways to help

- **Add a site** — one entry in `src/userhunt/sites.py`, plus a test.
- **Report a wrong result** — open an issue with the handle and the site.
- **Improve the README** — examples and screenshots are welcome.
- **Star the repo** — it's the easiest way to help others find it.

## Pull requests

1. Fork, branch from `main`, keep the change focused.
2. Add or update a test in `tests/`.
3. Make sure `pytest` passes and `python -m build && twine check dist/*` is clean.
4. Describe what changed and why.

## Code style

- Python 3.9+ compatible, standard library first.
- Keep functions small; no new runtime dependencies without a good reason.
- Docstrings on public functions.

By contributing you agree your work is licensed under the MIT License.
