from dtech_mcp import kb


def test_load_json():
    d = kb.load_json()
    assert d["nazwa"] == "D-TECH sp. z o.o."
    assert d["kontakt"]["email"] == "biuro@d-tech.com.pl"


def test_list_docs():
    slugs = [d.slug for d in kb.list_docs()]
    assert "04-produkty" in slugs and "02-kontakt" in slugs


def test_search_utrzymanie_ruchu():
    hits = kb.search("utrzymanie ruchu")
    assert hits
    assert "CyMMeS" in hits[0].heading


def test_search_without_diacritics():
    assert kb.search("bialystok")


def test_get_product_case_insensitive():
    p = kb.get_product("fleximes")
    assert p["nazwa"] == "flexiMES"
    assert "przestoju" in p["opis"]
    assert kb.get_product("dt iiot")["nazwa"] == "DT-IIOT"


def test_get_product_unknown():
    assert kb.get_product("nieistniejacy") is None
