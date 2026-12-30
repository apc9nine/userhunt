<div align="center">

# userhunt

**Find a username across social sites from your terminal — one command, no API keys, no login.**

[![PyPI](https://img.shields.io/pypi/v/userhunt?color=blue&logo=pypi&logoColor=white)](https://pypi.org/project/userhunt/)
[![Release](https://img.shields.io/github/v/release/apc9nine/userhunt?color=blue&logo=github)](https://github.com/apc9nine/userhunt/releases)
[![Downloads](https://img.shields.io/github/downloads/apc9nine/userhunt/total?color=2ea44f&logo=github)](https://github.com/apc9nine/userhunt/releases)
[![Tests](https://img.shields.io/github/actions/workflow/status/apc9nine/userhunt/tests.yml?branch=main&label=tests)](https://github.com/apc9nine/userhunt/actions)
[![Python](https://img.shields.io/badge/python-3.9%2B-3776ab?logo=python&logoColor=white)](pyproject.toml)
[![License](https://img.shields.io/badge/license-MIT-2ea44f)](LICENSE)
[![Stars](https://img.shields.io/github/stars/apc9nine/userhunt?style=social)](https://github.com/apc9nine/userhunt/stargazers)

[**⬇ Download userhunt.exe**](https://github.com/apc9nine/userhunt/releases/latest/download/userhunt.exe) · [Quick start](#quick-start) · [Usage](#usage) · [FAQ](#faq)

</div>

![userhunt demo](https://raw.githubusercontent.com/apc9nine/userhunt/main/media/demo.gif)

`userhunt` is a tiny command-line **username search / OSINT tool**. Give it a handle and it checks 15 sites in parallel — GitHub, YouTube, Telegram, SoundCloud, Hacker News, Steam, HuggingFace, Docker Hub and more — and prints where the name exists. No API keys, no accounts, no browser.

## Features

| | |
| --- | --- |
| **One command** | `userhunt torvalds` — done in a second or two. |
| **Parallel checks** | All sites are queried concurrently; `--workers` tunes it. |
| **Paste a URL** | `userhunt https://github.com/torvalds` works as well as a bare handle or `@handle`. |
| **Clean signal** | `✓` found, `✗` not found, `?` inconclusive (blocked or timed out) — never a false "found" from a captcha page. |
| **Scriptable** | `--json` gives machine-readable output; `--found-only` trims the noise. |
| **Email mode** | `--email you@example.com` checks whether an address has a Gravatar. |
| **Zero config** | Pure Python + `requests`. Runs on Windows, macOS and Linux. |
| **Windows exe** | No Python? Grab the single-file `.exe` from Releases. |

## Install

**Windows (no Python needed):** download [`userhunt.exe`](https://github.com/apc9nine/userhunt/releases/latest/download/userhunt.exe) and run it from `cmd` or PowerShell:

```powershell
.\userhunt.exe torvalds
```

**Any platform with Python 3.9+:**

```bash
pip install userhunt
```

or without installing:

```bash
pipx install userhunt
```

## Quick start

```bash
# bare handle
userhunt torvalds

# @handle or profile URL
userhunt @torvalds
userhunt https://github.com/torvalds

# only the hits
userhunt torvalds --found-only

# pick sites
userhunt torvalds --sites github,youtube,huggingface

# machine-readable
userhunt torvalds --json > torvalds.json

# email -> Gravatar
userhunt --email you@example.com
```

## Usage

```
userhunt [-h] [--sites LIST] [--found-only] [--json] [--timeout SEC]
         [--workers N] [--email ADDR] [--list-sites] [--version]
         [username]
```

| Flag | What it does |
| --- | --- |
| `username` | A handle (`torvalds`), `@handle`, or a profile URL. |
| `--sites LIST` | Comma-separated site names to check. Default: all. |
| `--found-only` | Show only sites where the name exists. |
| `--json` | Print JSON instead of the table. |
| `--timeout SEC` | Per-site timeout in seconds (default: 10). |
| `--workers N` | Parallel checks (default: 12). |
| `--email ADDR` | Check an email address (Gravatar) instead of a username. |
| `--list-sites` | Print the supported sites and exit. |
| `--version` | Print the version and exit. |

### Example

```bash
$ userhunt torvalds
torvalds  —  10/15 sites
  ✓ GitHub       https://github.com/torvalds
  ✗ YouTube      https://www.youtube.com/@torvalds
  ✗ Dev.to       https://dev.to/torvalds
  ✗ Dribbble     https://dribbble.com/torvalds
  ✓ SoundCloud   https://soundcloud.com/torvalds
  ✓ Keybase      https://keybase.io/torvalds
  ✓ Pastebin     https://pastebin.com/u/torvalds
  ✓ HuggingFace  https://huggingface.co/torvalds
  ✓ DockerHub    https://hub.docker.com/u/torvalds
  ✗ itch.io      https://torvalds.itch.io/
  ✓ Substack     https://torvalds.substack.com/
  ✗ Mastodon     https://mastodon.social/@torvalds
  ✓ Telegram     https://t.me/torvalds
  ✓ HackerNews   https://news.ycombinator.com/user?id=torvalds
  ✓ Steam        https://steamcommunity.com/id/torvalds
```

```bash
$ userhunt torvalds --json
{
  "username": "torvalds",
  "found": 10,
  "checked": 15,
  "results": [
    {"site": "GitHub", "url": "https://github.com/torvalds", "found": true, "status": 200},
    ...
  ]
}
```

## Supported sites

GitHub · YouTube · Dev.to · Dribbble · SoundCloud · Keybase · Pastebin · HuggingFace · Docker Hub · itch.io · Substack · Mastodon · Telegram · Hacker News · Steam

Run `userhunt --list-sites` for the live list.

## How it works

Each site is one of two kinds:

- **Status check** — a `200` response means the profile exists, `404`/`410` means it doesn't.
- **Text check** — the site always answers `200`, so userhunt looks for a marker in the page (e.g. Telegram's `tgme_page_title`, or Hacker News' `no such user`).

Any other status (403, 429, 5xx, timeouts) is reported as `?` — inconclusive, never a guess.

## FAQ

**Is it free?**
Yes — MIT licensed, no signup, no API keys.

**Why "only" 15 sites?**
Because these 15 give a reliable yes/no without a headless browser. Adding a site is a one-line entry in `src/userhunt/sites.py` — PRs welcome.

**Does it check private accounts?**
No. It only confirms a public profile URL exists at the usual spot for that handle.

**Why do some results show `?`?**
The site rate-limited or blocked the request. Rerun, or lower `--workers`.

**Does it work on Windows / macOS / Linux?**
Yes — pure Python, plus a standalone `.exe` for Windows.

## Keywords

username search · username checker · osint username · find username · username availability · social media search · sherlock alternative · python cli · command line

## Contributing

Issues and PRs are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md). If userhunt saved you a search, a ⭐ helps other people find it.

## Related

**More from the same toolbox:** [reelpull](https://github.com/apc9nine/reelpull) — download Instagram Reels, TikTok videos and YouTube Shorts from the terminal.

## License

MIT — see [LICENSE](LICENSE).
