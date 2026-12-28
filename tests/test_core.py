"""Unit tests for userhunt (no network required)."""

import pytest

from userhunt import __version__
from userhunt.cli import build_parser, main
from userhunt.core import _classify, gravatar_url, normalize_query, select_sites
from userhunt.sites import SITES, Site


def test_version():
    assert isinstance(__version__, str) and __version__


def test_site_names_unique():
    names = [s.name.lower() for s in SITES]
    assert len(names) == len(set(names))


def test_all_sites_have_https():
    assert all(s.url.startswith("https://") for s in SITES)


@pytest.mark.parametrize(
    "raw, expected",
    [
        ("torvalds", "torvalds"),
        ("@torvalds", "torvalds"),
        ("  torvalds  ", "torvalds"),
        ("https://github.com/torvalds", "torvalds"),
        ("https://github.com/torvalds/", "torvalds"),
        ("https://www.youtube.com/@mrbeast", "mrbeast"),
        ("https://www.instagram.com/instagram/", "instagram"),
    ],
)
def test_normalize_query(raw, expected):
    assert normalize_query(raw) == expected


def test_gravatar_url_is_md5():
    # md5("example@example.com") is well known
    assert gravatar_url("Example@Example.com ") == (
        "https://www.gravatar.com/avatar/23463b99b62a72f26ed677cc556c44e8?d=404"
    )


def test_classify_status():
    s = Site("GitHub", "https://github.com/{u}")
    assert _classify(s, 200, "") is True
    assert _classify(s, 404, "") is False
    assert _classify(s, 410, "") is False
    assert _classify(s, 403, "") is None
    assert _classify(s, 500, "") is None


def test_classify_text_markers():
    found_marker = Site("Telegram", "https://t.me/{u}", mode="text", found_marker="tgme_page_title")
    assert _classify(found_marker, 200, "<div class='tgme_page_title'>x</div>") is True
    assert _classify(found_marker, 200, "<html>nothing</html>") is False

    missing_marker = Site("Steam", "https://steamcommunity.com/id/{u}", mode="text",
                          missing_marker="specified profile could not be found")
    assert _classify(missing_marker, 200, "specified profile could not be found") is False
    assert _classify(missing_marker, 200, "<h1>profile</h1>") is True


def test_select_sites():
    chosen = select_sites(["github", "YouTube", "nope"])
    assert [s.name for s in chosen] == ["GitHub", "YouTube"]


def test_parser_defaults():
    args = build_parser().parse_args(["torvalds"])
    assert args.username == "torvalds"
    assert args.found_only is False
    assert args.json is False
    assert args.timeout == 10.0


def test_main_version(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    assert "userhunt" in capsys.readouterr().out


def test_main_no_args_prints_help(capsys):
    assert main([]) == 2
    assert "usage:" in capsys.readouterr().out


def test_main_list_sites(capsys):
    assert main(["--list-sites"]) == 0
    out = capsys.readouterr().out
    assert "GitHub" in out and "Steam" in out
