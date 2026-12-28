"""Core logic for userhunt: query normalisation and concurrent site checks."""

from __future__ import annotations

import hashlib
import re
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from typing import Iterable, Optional, Sequence
from urllib.parse import urlparse

import requests

from .sites import SITE_BY_NAME, SITES, Site

__all__ = [
    "Result",
    "USERNAME_RE",
    "normalize_query",
    "check_site",
    "hunt",
    "gravatar_url",
]

USERNAME_RE = re.compile(r"^[A-Za-z0-9._-]{1,40}$")

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0 Safari/537.36"
)


@dataclass
class Result:
    site: str
    url: str
    found: Optional[bool]  # True, False, or None when the check was inconclusive
    status: Optional[int] = None


def normalize_query(raw: str) -> str:
    """Turn a profile URL or a bare handle into a plain username."""
    raw = (raw or "").strip().strip("/")
    if raw.startswith("http://") or raw.startswith("https://"):
        path = urlparse(raw).path.strip("/")
        raw = path.split("/")[0] if path else raw
    return raw.lstrip("@").strip()


def gravatar_url(email: str) -> str:
    """Return the Gravatar URL for an email address (md5 of the trimmed lowercased address)."""
    digest = hashlib.md5(email.strip().lower().encode("utf-8")).hexdigest()
    return f"https://www.gravatar.com/avatar/{digest}?d=404"


def _classify(site: Site, status: int, body: str) -> Optional[bool]:
    if site.mode == "status":
        if status == 200:
            return True
        if status in (404, 410):
            return False
        return None
    # text mode
    low = body.lower()
    if site.found_marker:
        return site.found_marker.lower() in low
    if site.missing_marker:
        return site.missing_marker.lower() not in low
    return None


def check_site(
    session: requests.Session,
    site: Site,
    username: str,
    timeout: float = 10.0,
) -> Result:
    """Check one site for *username*. Never raises."""
    url = site.url.format(u=username)
    try:
        resp = session.get(
            url,
            timeout=timeout,
            allow_redirects=True,
            headers={
                "User-Agent": USER_AGENT,
                "Accept": "text/html,application/json;q=0.9,*/*;q=0.8",
            },
        )
    except requests.RequestException:
        return Result(site.name, url, None, None)

    body = ""
    if site.mode == "text":
        body = resp.text or ""
    found = _classify(site, resp.status_code, body)
    return Result(site.name, url, found, resp.status_code)


def _session() -> requests.Session:
    s = requests.Session()
    s.headers.update({"User-Agent": USER_AGENT})
    return s


def hunt(
    username: str,
    sites: Optional[Sequence[Site]] = None,
    timeout: float = 10.0,
    workers: int = 12,
) -> list[Result]:
    """Check *username* across *sites* concurrently and return results in site order."""
    chosen: Iterable[Site] = sites if sites is not None else SITES
    chosen = list(chosen)

    def task(site: Site) -> Result:
        # one session per task keeps thread-safety trivial
        with _session() as session:
            return check_site(session, site, username, timeout=timeout)

    with ThreadPoolExecutor(max_workers=max(1, min(workers, len(chosen) or 1))) as pool:
        results = list(pool.map(task, chosen))
    return results


def select_sites(names: Iterable[str]) -> list[Site]:
    """Resolve site names (case-insensitive) into Site objects."""
    out: list[Site] = []
    for name in names:
        site = SITE_BY_NAME.get(name.strip().lower())
        if site:
            out.append(site)
    return out
