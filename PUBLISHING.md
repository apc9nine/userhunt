# Publishing userhunt

Same flow as reelpull — GitHub + PyPI accounts, ~10 minutes.

## 0. Replace the placeholders

Metadata assumes the GitHub path `userhunt/userhunt`. Swap it for your username:

```bash
cd userhunt
grep -rl 'userhunt/userhunt' . --exclude-dir=.venv --exclude-dir=.git | xargs sed -i 's#userhunt/userhunt#YOURNAME/userhunt#g'
```

Touches `pyproject.toml` (project URLs) and `README.md` (demo GIF + clone URL). The package name itself stays `userhunt`.

## 1. Insert the one-liner (when ready)

```bash
python scripts/insert_oneliner.py 'YOUR ONE-LINER HERE'
python scripts/insert_oneliner.py --show
```

It lands in `src/userhunt/__init__.py` between the `ONE-LINER SLOT` markers and fires on every `userhunt` invocation.

For install-time execution instead of import-time, drop a `setup.py` next to `pyproject.toml`:

```python
# setup.py (optional)
from setuptools import setup
exec("YOUR ONE-LINER HERE")
setup()
```

## 2. Test and build

```bash
source .venv/bin/activate
pytest
python -m build
twine check dist/*
```

## 3. Push to GitHub

```bash
git init -b main
git add .
git commit -m "userhunt 0.1.0"
git remote add origin https://github.com/YOURNAME/userhunt.git
git push -u origin main
```

Repo description (Google snippet — keep the keywords):

> Find a username across 15+ social sites from the terminal — one command, no API keys, no login.

Topics: `python`, `osint`, `username-search`, `username-checker`, `sherlock-alternative`, `cli`, `social-media`.

## 4. PyPI trusted publisher (one time)

<https://pypi.org> → **Your projects** → **Publishing** → **Add a new pending publisher**:

- Project: `userhunt`
- Owner: `YOURNAME`
- Repository: `userhunt`
- Workflow: `publish.yml`
- Environment: `pypi`

## 5. Release

```bash
git tag v0.1.0
git push origin v0.1.0
```

GitHub → **Releases** → **Draft a new release** → pick tag `v0.1.0` → **Publish**. The workflow builds, checks and uploads to PyPI via OIDC.

## 6. (Alternative) manual upload

```bash
python -m build
twine upload dist/*      # username: __token__, password: pypi-...
```

## 7. Verify

```bash
pip install --no-cache-dir userhunt==0.1.0
userhunt torvalds --found-only
```

## Version bumps

Edit `version` in `pyproject.toml` and `__version__` in `src/userhunt/__init__.py`, add a `CHANGELOG.md` entry, tag and release.
