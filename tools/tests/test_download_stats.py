"""Testes do painel de estatísticas de downloads (API simulada)."""

from __future__ import annotations

import io
import json
import sys
from datetime import datetime, timezone
from email.message import Message
from pathlib import Path
from urllib.error import HTTPError

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import download_stats as stats  # noqa: E402


def asset(name, count=0, size=10, release="v1", published="2026-01-01T00:00:00Z"):
    return stats.Asset(release, published, name, size, count, *stats.classify(name))


def fake_releases(releases):
    def fetch(url, token=None):
        if "/releases?" in url:
            page = int(url.rsplit("page=", 1)[1])
            return releases if page == 1 else []
        release_id = int(url.split("/releases/")[1].split("/")[0])
        release = next(r for r in releases if r["id"] == release_id)
        page = int(url.rsplit("page=", 1)[1])
        return release["assets"] if page == 1 else []

    return fetch


def test_classification():
    assert stats.classify("FacePrivacyCCTV-Setup-2.1.6-Windows11-x64.exe") == ("installer", "windows")
    assert stats.classify("FacePrivacyCCTV-Linux-x86_64-2.1.7.tar.gz") == ("installer", "linux")
    assert stats.classify("package-linux-2.1.6.zip") == ("installer", "linux")
    assert stats.classify("package-2.1.6-to-2.1.7-linux.zip") == ("patch", "linux")
    assert stats.classify("manifest.fpc-update.json") == ("metadata", "unknown")
    assert stats.classify("SHA256SUMS.txt") == ("metadata", "unknown")
    assert stats.classify("random.txt") == ("other", "unknown")


def test_pagination_of_releases_and_assets():
    releases = [{"id": 1, "tag_name": "v1", "published_at": "", "assets": []}]
    pages = {1: [{"id": i, "tag_name": f"v{i}", "published_at": "", "assets": []} for i in range(100)],
             2: [{"id": 100, "tag_name": "v100", "published_at": "", "assets": []}]}

    def fetch(url, token=None):
        page = int(url.rsplit("page=", 1)[1])
        return pages.get(page, [])

    assert len(stats.fetch_releases("r", None, fetch)) == 101

    asset_pages = {1: [{"name": f"a{i}.exe", "download_count": 1} for i in range(100)],
                   2: [{"name": "b.exe", "download_count": 2}]}
    def fetch_assets(url, token=None):
        page = int(url.rsplit("page=", 1)[1])
        return asset_pages.get(page, [])

    assert len(stats.fetch_assets("r", 1, None, fetch_assets)) == 101


def test_collect_multiple_assets_and_dedup():
    releases = [{
        "id": 7, "tag_name": "v2.1.7", "published_at": "2026-01-02T00:00:00Z",
        "assets": [
            {"name": "app-linux.tar.gz", "download_count": 5},
            {"name": "manifest.fpc-update.json", "download_count": 40},
            {"name": "app-linux.tar.gz", "download_count": 3},  # duplicado com contagem menor
        ],
    }]
    collected = stats.collect("r", None, fake_releases(releases))
    assert len(collected) == 2
    assert next(a for a in collected if a.name == "app-linux.tar.gz").download_count == 5


def test_totals_separate_installers_patches_and_metadata():
    assets = [
        asset("Setup-Windows.exe", 10), asset("Linux.tar.gz", 7),
        asset("package-2.1.6-to-2.1.7-linux.zip", 100), asset("manifest.fpc-update.json", 50),
    ]
    totals = stats.totals(assets)
    assert totals["installers"] == 17
    assert totals["windows"] == 10 and totals["linux"] == 7
    assert totals["patches"] == 100
    assert totals["metadata"] == 50
    assert totals["all"] == 167


def test_zero_downloads_are_kept():
    assets = [asset("Setup-Windows.exe", 0)]
    assert stats.totals(assets)["windows"] == 0


def test_daily_snapshots_and_delta(tmp_path):
    docs = tmp_path / "docs"
    first = datetime(2026, 12, 23, 10, tzinfo=timezone.utc)
    second = datetime(2026, 12, 24, 10, tzinfo=timezone.utc)

    def fetch_for(count):
        def fetch(url, token=None):
            if "/releases?" in url:
                return [{"id": 1, "tag_name": "v1", "published_at": "", "assets": []}] if "page=1" in url else []
            return [{"name": "Setup-Windows.exe", "download_count": count}] if "page=1" in url else []
        return fetch

    stats.run("r", docs, None, first, fetch_for(10))
    snapshot = stats.run("r", docs, None, second, fetch_for(14))

    files = sorted(path.name for path in (docs / "stats").glob("*.json"))
    assert files == ["2026-12-23.json", "2026-12-24.json"]
    markdown = (docs / "download-stats.md").read_text()
    assert "Variação desde o snapshot anterior" in markdown
    assert "| **Todos** | **+4** |" in markdown
    assert snapshot["totals"]["windows"] == 14


def test_removed_asset_is_not_counted_again(tmp_path):
    docs = tmp_path / "docs"
    first = datetime(2026, 12, 23, tzinfo=timezone.utc)
    second = datetime(2026, 12, 24, tzinfo=timezone.utc)

    def fetch(assets):
        def inner(url, token=None):
            if "/releases?" in url:
                return [{"id": 1, "tag_name": "v1", "published_at": "", "assets": []}] if "page=1" in url else []
            return assets if "page=1" in url else []
        return inner

    stats.run("r", docs, None, first, fetch([
        {"name": "a.exe", "download_count": 5}, {"name": "b.exe", "download_count": 8},
    ]))
    stats.run("r", docs, None, second, fetch([{"name": "a.exe", "download_count": 6}]))

    markdown = (docs / "download-stats.md").read_text()
    assert "| **Todos** | **+1** |" in markdown
    old = json.loads((docs / "stats" / "2026-12-23.json").read_text())
    assert {item["name"] for item in old["assets"]} == {"a.exe", "b.exe"}


def test_repeated_collection_same_day_is_idempotent(tmp_path):
    docs = tmp_path / "docs"
    now = datetime(2026, 12, 23, tzinfo=timezone.utc)
    fetch = fake_releases([{"id": 1, "tag_name": "v1", "published_at": "", "assets": [
        {"name": "a.exe", "download_count": 3},
    ]}])
    stats.run("r", docs, None, now, fetch)
    first = (docs / "stats" / "2026-12-23.json").read_text()
    markdown = (docs / "download-stats.md").read_text()
    stats.run("r", docs, None, now, fetch)
    assert len(list((docs / "stats").glob("*.json"))) == 1
    assert (docs / "stats" / "2026-12-23.json").read_text() == first, "timestamp mudou sem dados novos"
    assert (docs / "download-stats.md").read_text() == markdown
    assert "Variação desde o snapshot anterior" not in markdown


def test_markdown_has_required_sections(tmp_path):
    docs = tmp_path / "docs"
    now = datetime(2026, 12, 23, tzinfo=timezone.utc)
    stats.run("r", docs, None, now, fake_releases([{"id": 1, "tag_name": "v1",
        "published_at": "2026-01-01T00:00:00Z", "assets": [
            {"name": "FacePrivacyCCTV-Linux-x86_64-2.1.7.tar.gz", "download_count": 4},
            {"name": "manifest.fpc-update.json", "download_count": 30},
        ]}]))
    markdown = (docs / "download-stats.md").read_text()
    for section in ("# Download Statistics", "## Resumo", "## Por versão", "## Ficheiros", "## Limitações"):
        assert section in markdown
    assert "não são utilizadores únicos" in markdown
    assert "token" not in markdown.lower()


def test_snapshot_has_no_sensitive_fields(tmp_path):
    docs = tmp_path / "docs"
    now = datetime(2026, 12, 23, tzinfo=timezone.utc)
    stats.run("r", docs, None, now, fake_releases([{"id": 1, "tag_name": "v1",
        "published_at": "", "assets": [{"name": "a.exe", "download_count": 1}]}]))
    payload = json.loads((docs / "stats" / "2026-12-23.json").read_text())
    text = json.dumps(payload).lower()
    for forbidden in ("authorization", "token", "ip_address", "user_id"):
        assert forbidden not in text


def test_network_failure_is_reported(monkeypatch, capsys):
    def broken(url, token=None):
        raise RuntimeError("Falha de rede em https://api.github.com: temporario")

    monkeypatch.setattr(stats, "collect", lambda repo, token, fetch: broken(url=None))
    assert stats.main(["--docs", "/tmp/nao-usado"]) == 1
    assert "ERRO:" in capsys.readouterr().err


class _Response:
    def __init__(self, payload):
        self._payload = payload

    def read(self):
        return json.dumps(self._payload).encode()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


def test_rate_limit_is_retried_without_leaking_token(monkeypatch):
    headers = Message()
    headers["X-RateLimit-Reset"] = "1000"
    error = HTTPError("https://api.github.com", 403, "rate limit", headers, io.BytesIO(b"{}"))
    calls = {"n": 0}
    sleeps = []

    def fake_urlopen(request, timeout=30):
        calls["n"] += 1
        if calls["n"] == 1:
            raise error
        return _Response({"ok": True})

    monkeypatch.setattr(stats, "urlopen", fake_urlopen)
    monkeypatch.setattr(stats.time, "time", lambda: 900)
    result = stats.fetch_json("https://api.github.com/x", "segredo", sleep=sleeps.append)
    assert result == {"ok": True}
    assert sleeps == [60]
