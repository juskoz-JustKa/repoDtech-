# Serwer MCP „dtech-wiedza”

Serwer MCP udostępnia bazę wiedzy o firmie D-TECH sp. z o.o. w Claude Desktop. Działa lokalnie, przez stdio. Nie potrzebuje internetu, bo czyta tylko pliki z tego repozytorium: `baza-wiedzy/*.md` i `data/dtech.json`.

## Co udostępnia

**Narzędzia**

| Narzędzie | Opis |
|---|---|
| `szukaj(zapytanie, limit=5)` | Wyszukiwanie w całej bazie. Ignoruje wielkość liter i polskie znaki, toleruje odmianę słów. |
| `dane_firmy()` | Nazwa, KRS, NIP, dane rejestrowe, historia, zespół. |
| `kontakt()` | Adres, e-mail, telefony, LinkedIn. |
| `lista_uslug()` | Lista usług. |
| `lista_produktow()` | Produkty z krótkimi opisami. |
| `produkt(nazwa)` | Pełny opis produktu: flexiMES, CyMMeS, flexiTOOL, flexiVIEW lub DT-IIOT. |
| `klienci_i_partnerzy()` | Klienci, partnerzy, marki sprzętu, referencje. |

**Zasoby**
- `dtech://baza/<plik>`: każdy plik z `baza-wiedzy/`.
- `dtech://dane.json`: zawartość pliku `data/dtech.json`.

**Prompt**
- `porownaj_produkty(produkt_a, produkt_b, potrzeba)`: porównuje dwa produkty. Jeśli podasz tylko `potrzeba`, dobiera produkt do potrzeby zakładu.

## Instalacja

Potrzebny jest Python 3.10 lub nowszy.

1. Sklonuj repozytorium.
2. Wybierz jeden z wariantów:
   - **A (zalecany):** zainstaluj [uv](https://docs.astral.sh/uv/). Nic więcej nie trzeba instalować.
   - **B:** zainstaluj serwer przez pip, najlepiej w środowisku wirtualnym:

     ```bash
     pip install -e mcp-server
     ```

## Konfiguracja Claude Desktop

1. Otwórz plik `claude_desktop_config.json`. Najprościej: w Claude Desktop wybierz **Settings → Developer → Edit Config**. Lokalizacja pliku:
   - Windows: `%APPDATA%\Claude\claude_desktop_config.json`
   - macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`
2. Dodaj konfigurację serwera.

   **Wariant A (uv).** Podmień ścieżkę na własną:

   ```json
   {
     "mcpServers": {
       "dtech-wiedza": {
         "command": "uv",
         "args": ["run", "--directory", "C:\\sciezka\\do\\repoDtech-\\mcp-server", "dtech-mcp"]
       }
     }
   }
   ```

   **Wariant B (pip).** W `command` podaj pełną ścieżkę do Pythona, w którym zainstalowano serwer:

   ```json
   {
     "mcpServers": {
       "dtech-wiedza": {
         "command": "C:\\sciezka\\do\\python.exe",
         "args": ["-m", "dtech_mcp.server"]
       }
     }
   }
   ```

3. Zrestartuj Claude Desktop. Serwer „dtech-wiedza” pojawi się na liście narzędzi.

Baza może leżeć w innym miejscu niż repozytorium. Wtedy dodaj do konfiguracji serwera `"env": {"DTECH_KB_DIR": "<ścieżka do katalogu z baza-wiedzy/ i data/>"}`.

## Testy

```bash
pip install -e "mcp-server[test]"
```

```bash
pytest mcp-server/tests
```

## Uwagi
- Serwer wymaga pakietu `mcp` w wersji 1.x. Zależność jest przypięta jako `mcp>=1.2,<2`, bo wersja 2.x zmieniła API (`FastMCP` → `MCPServer`).
- Po zmianie plików bazy wystarczy zrestartować Claude Desktop.
