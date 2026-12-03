"""Serwer MCP „dtech-wiedza” (stdio) z bazą wiedzy o firmie D-TECH sp. z o.o."""

from __future__ import annotations

import json

from mcp.server.fastmcp import FastMCP

from . import kb

mcp = FastMCP(
    "dtech-wiedza",
    instructions=(
        "Baza wiedzy o firmie D-TECH sp. z o.o. (Białystok): dane firmy, kontakt, usługi IT, "
        "produkty dla przemysłu (flexiMES, CyMMeS, flexiTOOL, flexiVIEW, DT-IIOT), klienci i partnerzy. "
        "Odpowiadaj wyłącznie na podstawie tych danych i podawaj źródło (plik/sekcja)."
    ),
)


def _fmt(data) -> str:
    return json.dumps(data, ensure_ascii=False, indent=2)


# ---------- narzędzia ----------


@mcp.tool()
def szukaj(zapytanie: str, limit: int = 5) -> str:
    """Przeszukuje całą bazę wiedzy D-TECH i zwraca najlepiej pasujące fragmenty ze źródłem."""
    hits = kb.search(zapytanie, max(1, min(limit, 20)))
    if not hits:
        return f"Brak wyników dla: {zapytanie!r}. Spróbuj innych słów."
    parts = [
        f"### {i}. {h.heading}\nŹródło: baza-wiedzy/{h.slug}.md\n\n{h.snippet}"
        for i, h in enumerate(hits, 1)
    ]
    return "\n\n---\n\n".join(parts)


@mcp.tool()
def dane_firmy() -> str:
    """Podstawowe dane firmy D-TECH: nazwa, KRS, NIP, rejestr, historia, zespół, grupa docelowa."""
    d = kb.load_json()
    keys = ["nazwa", "www", "rejestr", "dzialalnosc_od", "zespol", "grupa_docelowa",
            "liczba_klientow_produkcyjnych", "stan_na"]
    return _fmt({k: d[k] for k in keys if k in d})


@mcp.tool()
def kontakt() -> str:
    """Dane kontaktowe D-TECH: adres, e-mail, telefony (biuro, serwis), LinkedIn."""
    return _fmt(kb.load_json()["kontakt"])


@mcp.tool()
def lista_uslug() -> str:
    """Lista usług oferowanych przez D-TECH. Szczegóły w zasobie dtech://baza/03-uslugi."""
    uslugi = kb.load_json()["uslugi"]
    return "\n".join(f"- {u}" for u in uslugi) + "\n\nSzczegóły: baza-wiedzy/03-uslugi.md"


@mcp.tool()
def lista_produktow() -> str:
    """Lista produktów (oprogramowania dla przemysłu) D-TECH z krótkimi opisami."""
    return "\n".join(f"- **{k}**: {v}" for k, v in kb.load_json()["produkty"].items())


@mcp.tool()
def produkt(nazwa: str) -> str:
    """Pełny opis produktu D-TECH, np. flexiMES, CyMMeS, flexiTOOL, flexiVIEW, DT-IIOT."""
    p = kb.get_product(nazwa)
    if p is None:
        return f"Nie znaleziono produktu {nazwa!r}. Dostępne: {', '.join(kb.product_names())}."
    return f"# {p['nazwa']}\n\n{p['skrot']}\n\n{p['opis']}\n\nŹródło: baza-wiedzy/04-produkty.md".strip()


@mcp.tool()
def klienci_i_partnerzy() -> str:
    """Klienci, partnerzy, marki sprzętu i referencje D-TECH."""
    d = kb.load_json()
    out = {
        "klienci": d["klienci"],
        "liczba_klientow_produkcyjnych": d.get("liczba_klientow_produkcyjnych"),
        "partnerzy": d["partnerzy"],
        "marki_sprzetu": d["marki_sprzetu"],
    }
    return _fmt(out) + "\n\nReferencje:\n" + kb.read_doc("06-klienci-i-referencje")


# ---------- zasoby ----------


def _make_reader(slug: str):
    def reader() -> str:
        return kb.read_doc(slug)

    reader.__name__ = f"baza_{slug.replace('-', '_')}"
    return reader


def _register_doc_resources() -> None:
    for doc in kb.list_docs():
        reader = _make_reader(doc.slug)
        mcp.resource(
            f"dtech://baza/{doc.slug}",
            name=doc.slug,
            description=doc.title,
            mime_type="text/markdown",
        )(reader)


_register_doc_resources()


@mcp.resource("dtech://dane.json", name="dane.json",
              description="Najważniejsze dane o D-TECH w formacie JSON",
              mime_type="application/json")
def dane_json() -> str:
    return kb.json_path().read_text(encoding="utf-8")


# ---------- prompt ----------


@mcp.prompt()
def porownaj_produkty(produkt_a: str, produkt_b: str = "", potrzeba: str = "") -> str:
    """Porównuje dwa produkty D-TECH albo dobiera produkt do opisanej potrzeby zakładu."""
    names = [n for n in (produkt_a, produkt_b) if n.strip()]
    if potrzeba.strip() and not produkt_b.strip():
        names = kb.product_names()
    blocks = []
    for n in names:
        p = kb.get_product(n)
        blocks.append(
            f"### {p['nazwa']}\n{p['skrot']}\n\n{p['opis']}" if p
            else f"### {n}\n(Brak produktu o tej nazwie w bazie wiedzy.)"
        )
    if potrzeba.strip():
        task = (
            f"Potrzeba zakładu: {potrzeba}\n\n"
            "Dobierz najlepiej pasujący produkt (lub zestaw produktów) D-TECH i uzasadnij wybór. "
            "Przedstaw porównanie kandydatów w tabeli: funkcje, dla kogo, integracje, dopasowanie do potrzeby."
        )
    else:
        task = (
            "Porównaj poniższe produkty D-TECH w tabeli (kolumny: funkcje, dla kogo, integracje, "
            "tryb pracy), a następnie krótko napisz, kiedy wybrać który."
        )
    return (
        f"{task}\n\nKorzystaj wyłącznie z poniższych opisów z bazy wiedzy D-TECH. "
        "Jeśli jakiejś informacji brakuje, napisz to wprost zamiast zgadywać.\n\n"
        + "\n\n".join(blocks)
    )


def main() -> None:
    mcp.run()  # transport stdio


if __name__ == "__main__":
    main()
