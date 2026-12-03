"""Ładowanie i przeszukiwanie bazy wiedzy D-TECH (pliki Markdown + JSON)."""

from __future__ import annotations

import json
import os
import re
import unicodedata
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path


def kb_root() -> Path:
    """Katalog główny bazy: zmienna DTECH_KB_DIR albo root repozytorium."""
    env = os.environ.get("DTECH_KB_DIR")
    if env:
        return Path(env).expanduser().resolve()
    return Path(__file__).resolve().parents[2]


def docs_dir() -> Path:
    return kb_root() / "baza-wiedzy"


def json_path() -> Path:
    return kb_root() / "data" / "dtech.json"


@lru_cache(maxsize=1)
def load_json() -> dict:
    return json.loads(json_path().read_text(encoding="utf-8"))


def normalize(text: str) -> str:
    """Małe litery, bez polskich znaków diakrytycznych."""
    text = text.lower().replace("ł", "l")
    text = unicodedata.normalize("NFKD", text)
    return "".join(c for c in text if not unicodedata.combining(c))


@dataclass(frozen=True)
class Doc:
    slug: str
    title: str
    path: Path


def list_docs() -> list[Doc]:
    docs = []
    for path in sorted(docs_dir().glob("*.md")):
        title = path.stem
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("# "):
                title = line[2:].strip()
                break
        docs.append(Doc(slug=path.stem, title=title, path=path))
    return docs


def read_doc(slug: str) -> str:
    for doc in list_docs():
        if doc.slug == slug:
            return doc.path.read_text(encoding="utf-8")
    raise KeyError(slug)


@dataclass(frozen=True)
class Section:
    slug: str
    heading: str
    level: int
    text: str


_HEADING = re.compile(r"^(#{1,3})\s+(.*)$")


def sections(slug: str | None = None) -> list[Section]:
    """Dzieli pliki na sekcje według nagłówków #, ## i ###."""
    out: list[Section] = []
    for doc in list_docs():
        if slug and doc.slug != slug:
            continue
        heading, level, buf = doc.title, 1, []
        for line in doc.path.read_text(encoding="utf-8").splitlines():
            m = _HEADING.match(line)
            if m:
                if "".join(buf).strip():
                    out.append(Section(doc.slug, heading, level, "\n".join(buf).strip()))
                heading, level, buf = m.group(2).strip(), len(m.group(1)), []
            else:
                buf.append(line)
        if "".join(buf).strip():
            out.append(Section(doc.slug, heading, level, "\n".join(buf).strip()))
    return out


def _stems(query: str) -> list[str]:
    words = re.findall(r"[\w-]+", normalize(query))
    # Prosty „stemming” dla polskiej odmiany: porównujemy początek słowa.
    return [w[:5] if len(w) > 5 else w for w in words if len(w) > 1]


@dataclass(frozen=True)
class Hit:
    slug: str
    heading: str
    score: int
    snippet: str


def search(query: str, limit: int = 5) -> list[Hit]:
    stems = _stems(query)
    if not stems:
        return []
    hits = []
    for sec in sections():
        words = re.findall(r"[\w-]+", normalize(sec.heading + " " + sec.text))
        head_words = set(re.findall(r"[\w-]+", normalize(sec.heading)))
        score = 0
        matched = 0
        for stem in stems:
            n = sum(1 for w in words if w.startswith(stem))
            if n:
                matched += 1
                score += n + (3 if any(w.startswith(stem) for w in head_words) else 0)
        if score:
            # Premia za dopasowanie wszystkich słów zapytania.
            score += 5 * matched if matched == len(stems) else 0
            snippet = sec.text if len(sec.text) <= 600 else sec.text[:600].rstrip() + " …"
            hits.append(Hit(sec.slug, sec.heading, score, snippet))
    hits.sort(key=lambda h: h.score, reverse=True)
    return hits[:limit]


def product_names() -> list[str]:
    return list(load_json()["produkty"].keys())


def get_product(name: str) -> dict | None:
    """Zwraca {'nazwa', 'skrot', 'opis'} albo None, gdy produkt nie istnieje."""
    key = normalize(name).replace(" ", "").replace("-", "")
    for prod, short in load_json()["produkty"].items():
        if normalize(prod).replace("-", "") == key:
            full = ""
            for sec in sections("04-produkty"):
                if sec.level == 2 and normalize(prod) in normalize(sec.heading):
                    full = f"## {sec.heading}\n\n{sec.text}"
                    break
            return {"nazwa": prod, "skrot": short, "opis": full}
    return None
