"""Site definitions for userhunt.

Each entry is a :class:`Site`. Two detection modes are supported:

* ``status`` — a 200 means the profile exists, 404/410 means it doesn't.
* ``text``   — the page is always 200, so we look for a marker string
  (``found_marker`` must be present, ``missing_marker`` must be absent).
"""

from __future__ import annotations

from dataclasses import dataclass

__all__ = ["Site", "SITES", "SITE_BY_NAME"]


@dataclass(frozen=True)
class Site:
    name: str
    url: str
    mode: str = "status"
    found_marker: str = ""
    missing_marker: str = ""


SITES: tuple[Site, ...] = (
    Site("GitHub", "https://github.com/{u}"),
    Site("YouTube", "https://www.youtube.com/@{u}"),
    Site("Dev.to", "https://dev.to/{u}"),
    Site("Dribbble", "https://dribbble.com/{u}"),
    Site("SoundCloud", "https://soundcloud.com/{u}"),
    Site("Keybase", "https://keybase.io/{u}"),
    Site("Pastebin", "https://pastebin.com/u/{u}"),
    Site("HuggingFace", "https://huggingface.co/{u}"),
    Site("DockerHub", "https://hub.docker.com/u/{u}"),
    Site("itch.io", "https://{u}.itch.io/"),
    Site("Substack", "https://{u}.substack.com/"),
    Site("Mastodon", "https://mastodon.social/@{u}"),
    Site(
        "Telegram",
        "https://t.me/{u}",
        mode="text",
        found_marker="tgme_page_title",
    ),
    Site(
        "HackerNews",
        "https://news.ycombinator.com/user?id={u}",
        mode="text",
        missing_marker="no such user",
    ),
    Site(
        "Steam",
        "https://steamcommunity.com/id/{u}",
        mode="text",
        missing_marker="specified profile could not be found",
    ),
)

SITE_BY_NAME: dict[str, Site] = {s.name.lower(): s for s in SITES}
