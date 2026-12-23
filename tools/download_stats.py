#!/usr/bin/env python3
"""Painel de estatísticas de downloads do FacePrivacy CCTV.

Consulta a GitHub REST API (paginada), guarda snapshots diários agregados e
gera docs/download-stats.md. Não recolhe dados pessoais, IPs ou utilizadores:
apenas contagens acumuladas por ficheiro publicadas pelo GitHub.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

API = "https://api.github.com"
DEFAULT_REPO = "codekiller79/FacePrivacyCCTV-Downloads"
KINDS = ("installer", "patch", "metadata", "other")
OS_NAMES = ("windows", "linux", "unknown")


@dataclass(frozen=True)
class Asset:
    release: str
    published_at: str
    name: str
    size: int
    download_count: int
    kind: str
    os_name: str

    @property
    def key(self) -> str:
        return f"{self.release}/{self.name}"


def classify(name: str) -> tuple[str, str]:
    """(tipo, sistema) a partir do nome do ficheiro. Nunca conta metadados como instalações."""
    lower = name.lower()
    if "manifest" in lower or lower.startswith("sha256") or lower.endswith(".sha256"):
        return "metadata", "unknown"
    if lower.endswith(".exe") or "windows" in lower or "setup" in lower:
        return "installer", "windows"
    if "-to-" in lower or "patch" in lower or lower.startswith("patch-"):
        return "patch", "linux" if "linux" in lower else "unknown"
    if lower.endswith(".tar.gz") and ("linux" in lower or "faceprivacy" in lower):
        return "installer", "linux"
    if lower.startswith("package-") and "linux" in lower:
        return "installer", "linux"
    return "other", "unknown"


def fetch_json(url: str, token: str | None = None, *, retries: int = 3,
               sleep: Callable[[float], None] = time.sleep) -> object:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "FacePrivacyCCTV-download-stats",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    for attempt in range(retries):
        try:
            with urlopen(Request(url, headers=headers), timeout=30) as response:
                return json.loads(response.read().decode("utf-8"))
        except HTTPError as exc:
            if exc.code in (403, 429) and attempt + 1 < retries:
                reset = exc.headers.get("X-RateLimit-Reset")
                wait = min(60, max(5, int(reset) - int(time.time()) + 1)) if reset else 10
                sleep(wait)
                continue
            raise RuntimeError(f"GitHub API respondeu {exc.code} para {url}") from exc
        except URLError as exc:
            if attempt + 1 < retries:
                sleep(5)
                continue
            raise RuntimeError(f"Falha de rede em {url}: {exc.reason}") from exc
    raise RuntimeError(f"Sem resposta da API para {url}")


def _paginate(url: str, token: str | None, fetch: Callable[..., object]) -> list[dict]:
    items: list[dict] = []
    page = 1
    while True:
        batch = fetch(f"{url}?per_page=100&page={page}", token)
        if not isinstance(batch, list):
            raise RuntimeError(f"Resposta inesperada da API para {url}")
        items.extend(batch)
        if len(batch) < 100:
            return items
        page += 1


def fetch_releases(repo: str, token: str | None, fetch=fetch_json) -> list[dict]:
    return _paginate(f"{API}/repos/{repo}/releases", token, fetch)


def fetch_assets(repo: str, release_id: int, token: str | None, fetch=fetch_json) -> list[dict]:
    return _paginate(f"{API}/repos/{repo}/releases/{release_id}/assets", token, fetch)


def collect(repo: str, token: str | None, fetch=fetch_json) -> list[Asset]:
    """Todas as releases/assets, sem duplicar o mesmo ficheiro."""
    unique: dict[str, Asset] = {}
    for release in fetch_releases(repo, token, fetch):
        tag = str(release.get("tag_name") or release.get("id") or "?")
        published = str(release.get("published_at") or "")
        for raw in fetch_assets(repo, int(release["id"]), token, fetch):
            name = str(raw.get("name") or "").strip()
            if not name:
                continue
            count = int(raw.get("download_count") or 0)
            if count < 0:
                raise RuntimeError(f"Contagem negativa para {tag}/{name}")
            kind, os_name = classify(name)
            asset = Asset(tag, published, name, int(raw.get("size") or 0), count, kind, os_name)
            previous = unique.get(asset.key)
            if previous is None or asset.download_count > previous.download_count:
                unique[asset.key] = asset
    return sorted(unique.values(), key=lambda a: (a.release, a.name))


def totals(assets: list[Asset]) -> dict[str, int]:
    def total(**match) -> int:
        return sum(
            a.download_count for a in assets
            if all(getattr(a, key) == value for key, value in match.items())
        )

    return {
        "all": total(),
        "installers": total(kind="installer"),
        "windows": total(kind="installer", os_name="windows"),
        "linux": total(kind="installer", os_name="linux"),
        "patches": total(kind="patch"),
        "metadata": total(kind="metadata"),
        "other": total(kind="other"),
        "assets": len(assets),
    }


def snapshot_payload(assets: list[Asset], repo: str, now: datetime) -> dict:
    return {
        "generated_at": now.astimezone(timezone.utc).isoformat(timespec="seconds"),
        "repo": repo,
        "totals": totals(assets),
        "assets": [asdict(a) for a in assets],
    }


def load_snapshot(path: Path) -> dict | None:
    if not path.is_file():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def diff_snapshot(current: dict, previous: dict | None) -> dict[str, int] | None:
    """Novos downloads observados por asset comum; nunca inventa baseline.

    Assets que desapareceram ou que aparecem pela primeira vez não geram
    "novos downloads" falsos: são contados à parte.
    """
    if not previous:
        return None
    before = {f"{a['release']}/{a['name']}": a for a in previous.get("assets", [])}
    now = {f"{a['release']}/{a['name']}": a for a in current.get("assets", [])}
    result = {key: 0 for key in ("all", "installers", "windows", "linux", "patches",
                                "metadata", "other")}
    for key, asset in now.items():
        if key not in before:
            continue
        delta = max(0, int(asset["download_count"]) - int(before[key]["download_count"]))
        if not delta:
            continue
        result["all"] += delta
        kind, os_name = asset["kind"], asset["os_name"]
        if kind == "installer":
            result["installers"] += delta
            if os_name == "windows":
                result["windows"] += delta
            elif os_name == "linux":
                result["linux"] += delta
        elif kind in ("patch", "metadata", "other"):
            result[{"patch": "patches"}.get(kind, kind)] += delta
    result["new_assets"] = len(set(now) - set(before))
    result["removed_assets"] = len(set(before) - set(now))
    return result


def _per_version(assets: list[Asset]) -> list[tuple[str, int, int, int, str]]:
    versions: dict[str, list[Asset]] = {}
    for asset in assets:
        versions.setdefault(asset.release, []).append(asset)
    rows = []
    for release, items in versions.items():
        installers = sum(a.download_count for a in items if a.kind == "installer")
        windows = sum(a.download_count for a in items if a.kind == "installer" and a.os_name == "windows")
        linux = sum(a.download_count for a in items if a.kind == "installer" and a.os_name == "linux")
        patches = sum(a.download_count for a in items if a.kind == "patch")
        rows.append((release, installers, windows, linux, patches,
                     items[0].published_at if items else ""))
    rows.sort(key=lambda row: row[0], reverse=True)
    return rows


def render_markdown(snapshot: dict, previous: dict | None, now: datetime) -> str:
    assets = [Asset(**item) for item in snapshot["assets"]]
    totals_now = snapshot["totals"]
    delta = diff_snapshot(snapshot, previous)
    lines = [
        "# Download Statistics / Estatísticas de downloads",
        "",
        f"Última atualização: **{snapshot['generated_at']}** · "
        f"Repositório: [`{snapshot['repo']}`](https://github.com/{snapshot['repo']})",
        "",
        "> Contagens acumuladas publicadas pela GitHub API. **Downloads não são "
        "utilizadores únicos nem instalações concluídas.** Manifestos e checksums "
        "não contam como instalações.",
        "",
        "## Resumo",
        "",
        "| Métrica | Acumulado |",
        "| --- | ---: |",
        f"| Instaladores completos (Windows + Linux) | {totals_now['installers']} |",
        f"| Windows | {totals_now['windows']} |",
        f"| Linux | {totals_now['linux']} |",
        f"| Patches incrementais | {totals_now['patches']} |",
        f"| Manifestos/checksums | {totals_now['metadata']} |",
        f"| Outros | {totals_now['other']} |",
        f"| **Todos os downloads** | **{totals_now['all']}** |",
    ]
    if delta is not None:
        lines += [
            "",
            "## Variação desde o snapshot anterior",
            "",
            "| Métrica | Novos downloads |",
            "| --- | ---: |",
            f"| Instaladores | {delta.get('installers', 0):+d} |",
            f"| Windows | {delta.get('windows', 0):+d} |",
            f"| Linux | {delta.get('linux', 0):+d} |",
            f"| Patches | {delta.get('patches', 0):+d} |",
            f"| **Todos** | **{delta.get('all', 0):+d}** |",
            "",
            f"Assets novos sem baseline anterior: {delta.get('new_assets', 0)} · "
            f"assets removidos: {delta.get('removed_assets', 0)}. Um asset novo não "
            "entra como 'novos downloads' diários.",
        ]
    lines += [
        "",
        "## Por versão",
        "",
        "| Versão | Instaladores | Windows | Linux | Patches | Publicada em |",
        "| --- | ---: | ---: | ---: | ---: | --- |",
    ]
    for release, installers, windows, linux, patches, published in _per_version(assets):
        lines.append(
            f"| {release} | {installers} | {windows} | {linux} | {patches} | {published or '—'} |"
        )
    lines += [
        "",
        "## Ficheiros",
        "",
        "| Versão | Ficheiro | Tipo | Sistema | Downloads |",
        "| --- | --- | --- | --- | ---: |",
    ]
    for asset in sorted(assets, key=lambda a: (a.release, a.kind, a.name), reverse=True):
        lines.append(
            f"| {asset.release} | `{asset.name}` | {asset.kind} | {asset.os_name} "
            f"| {asset.download_count} |"
        )
    lines += [
        "",
        "## Limitações",
        "",
        "- A API do GitHub fornece contagens **acumuladas por ficheiro**, não "
        "utilizadores únicos, países ou instalações concluídas.",
        "- Um mesmo utilizador pode descarregar várias vezes; um patch não é "
        "uma instalação completa.",
        "- O histórico começa no primeiro snapshot; nada é inventado para datas "
        "anteriores.",
        "- Assets removidos deixam de aparecer; o seu último valor permanece nos "
        "snapshots antigos e nunca é contado duas vezes.",
        "- Não são recolhidos IPs, identificadores de utilizador nem telemetria.",
        "",
        "Histórico diário: [`docs/stats/`](stats/).",
        "",
    ]
    return "\n".join(lines)


def save_snapshot(docs: Path, snapshot: dict, now: datetime) -> Path:
    folder = docs / "stats"
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{now.date().isoformat()}.json"
    path.write_text(json.dumps(snapshot, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return path


def previous_snapshot(docs: Path, now: datetime) -> dict | None:
    folder = docs / "stats"
    if not folder.is_dir():
        return None
    today = now.date().isoformat()
    candidates = sorted(
        (path for path in folder.glob("*.json") if path.stem < today),
        key=lambda path: path.stem,
    )
    return load_snapshot(candidates[-1]) if candidates else None


def run(repo: str, docs: Path, token: str | None, now: datetime,
        fetch=fetch_json) -> dict:
    assets = collect(repo, token, fetch)
    snapshot = snapshot_payload(assets, repo, now)
    previous = previous_snapshot(docs, now)
    today_path = docs / "stats" / f"{now.date().isoformat()}.json"
    existing = load_snapshot(today_path)
    if (
        existing
        and existing.get("totals") == snapshot["totals"]
        and existing.get("assets") == snapshot["assets"]
    ):
        snapshot = existing  # sem alterações reais: mantém o timestamp e evita commits vazios
    else:
        save_snapshot(docs, snapshot, now)
    markdown = render_markdown(snapshot, previous, now)
    target = docs / "download-stats.md"
    if not target.is_file() or target.read_text(encoding="utf-8") != markdown:
        target.write_text(markdown, encoding="utf-8")
    return snapshot


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Estatísticas de downloads do FacePrivacy CCTV")
    parser.add_argument("--repo", default=DEFAULT_REPO)
    parser.add_argument("--docs", default="docs")
    parser.add_argument("--token", default=os.environ.get("GITHUB_TOKEN") or None)
    parser.add_argument("--now", default=None, help="Data ISO (testes)")
    args = parser.parse_args(argv)
    now = datetime.fromisoformat(args.now) if args.now else datetime.now(timezone.utc)
    try:
        snapshot = run(args.repo, Path(args.docs), args.token, now)
    except RuntimeError as exc:
        print(f"ERRO: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(snapshot["totals"], ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
