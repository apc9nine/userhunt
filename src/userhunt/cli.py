"""Command-line interface for userhunt."""

from __future__ import annotations

import argparse
import json
import sys
from typing import Iterable, Optional

import requests

from . import __version__
from .core import Result, gravatar_url, hunt, normalize_query, select_sites
from .sites import SITES

DESCRIPTION = "Find a username across social sites from the terminal."

EPILOG = """examples:
  userhunt torvalds
  userhunt @torvalds --found-only
  userhunt https://github.com/torvalds
  userhunt torvalds --sites github,youtube,huggingface
  userhunt torvalds --json > torvalds.json
  userhunt --email you@example.com
"""


class _Style:
    def __init__(self, enabled: bool) -> None:
        self.enabled = enabled

    def _w(self, code: str, text: str) -> str:
        return f"\033[{code}m{text}\033[0m" if self.enabled else text

    def bold(self, t: str) -> str:
        return self._w("1", t)

    def dim(self, t: str) -> str:
        return self._w("2", t)

    def green(self, t: str) -> str:
        return self._w("32", t)

    def red(self, t: str) -> str:
        return self._w("31", t)

    def yellow(self, t: str) -> str:
        return self._w("33", t)

    def cyan(self, t: str) -> str:
        return self._w("36", t)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="userhunt",
        description=DESCRIPTION,
        epilog=EPILOG,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    p.add_argument("username", nargs="?", help="username (or a profile URL) to look up")
    p.add_argument(
        "--sites",
        metavar="LIST",
        help="comma-separated sites to check (default: all). e.g. github,youtube",
    )
    p.add_argument("--found-only", action="store_true", help="show only sites where the name exists")
    p.add_argument("--json", action="store_true", help="print machine-readable JSON")
    p.add_argument("--timeout", type=float, default=10.0, metavar="SEC", help="per-site timeout (default: 10)")
    p.add_argument("--workers", type=int, default=12, metavar="N", help="parallel checks (default: 12)")
    p.add_argument("--email", metavar="ADDR", help="check an email address (Gravatar) instead of a username")
    p.add_argument("--list-sites", action="store_true", help="list supported sites and exit")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def _encodes(ch: str) -> bool:
    """True when the current stdout encoding can represent *ch*."""
    enc = getattr(sys.stdout, "encoding", None) or "utf-8"
    try:
        ch.encode(enc)
        return True
    except (UnicodeEncodeError, LookupError):
        return False


def _symbol(found: Optional[bool], style: _Style) -> str:
    ok, no = ("✓", "✗") if _encodes("✓") else ("+", "x")
    if found is True:
        return style.green(ok)
    if found is False:
        return style.red(no)
    return style.yellow("?")


def _render(results: list[Result], username: str, style: _Style, found_only: bool) -> None:
    shown = [r for r in results if r.found is True] if found_only else results
    hits = sum(1 for r in results if r.found is True)
    width = max((len(r.site) for r in results), default=0)

    dash = "—" if _encodes("—") else "-"
    print(style.bold(f"{username}") + style.dim(f"  {dash}  {hits}/{len(results)} sites"))
    for r in shown:
        print(f"  {_symbol(r.found, style)} {r.site:<{width}}  {style.dim(r.url)}")
    if found_only and not shown:
        print(style.dim("  no matches"))


def _email_mode(addr: str, style: _Style, as_json: bool) -> int:
    url = gravatar_url(addr)
    try:
        resp = requests.get(url, timeout=10, headers={"User-Agent": "userhunt"})
        exists = resp.status_code == 200
    except requests.RequestException as exc:
        print(f"userhunt: {exc}", file=sys.stderr)
        return 1
    if as_json:
        print(json.dumps({"email": addr, "gravatar": exists, "url": url}, indent=2))
        return 0
    mark = style.green("✓") if exists else style.red("✗")
    label = "has a Gravatar" if exists else "has no Gravatar"
    print(f"{mark} {addr} {label}")
    print(style.dim(f"  {url}"))
    return 0


def main(argv: Optional[Iterable[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors="replace")
        except (AttributeError, ValueError):
            pass
    style = _Style(enabled=sys.stdout.isatty())

    if args.list_sites:
        for s in SITES:
            print(s.name)
        return 0

    if args.email:
        return _email_mode(args.email, style, args.json)

    if not args.username:
        parser.print_help()
        return 2

    username = normalize_query(args.username)
    if not username:
        print("userhunt: empty username", file=sys.stderr)
        return 2

    sites = SITES
    if args.sites:
        wanted = [n.strip() for n in args.sites.split(",") if n.strip()]
        sites = select_sites(wanted)
        if not sites:
            print("userhunt: no known sites in --sites", file=sys.stderr)
            return 2

    results = hunt(username, sites=sites, timeout=args.timeout, workers=args.workers)

    if args.json:
        payload = {
            "username": username,
            "found": sum(1 for r in results if r.found is True),
            "checked": len(results),
            "results": [
                {"site": r.site, "url": r.url, "found": r.found, "status": r.status}
                for r in results
            ],
        }
        print(json.dumps(payload, indent=2))
        return 0

    _render(results, username, style, args.found_only)
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
