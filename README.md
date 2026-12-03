# Baza wiedzy o firmie D-TECH sp. z o.o.

Baza wiedzy o firmie **D-TECH sp. z o.o.** z Białegostoku. Firma zajmuje się usługami IT i oprogramowaniem dla przemysłu. Strona firmy: https://d-tech.com.pl/

## Mikroszkolenie: AI w zespole (`/index.html`)

W katalogu głównym repozytorium jest strona z prezentacją [index.html](index.html). Podsumowuje szkolenie z AI (część 1 i część 2) i rundę feedbacku przed przerwą. Zawiera:

- najważniejsze wnioski z obu części szkolenia;
- feedback uczestników i to, co z niego wynika;
- mikroszkolenie dla zespołu: sześć nawyków do pracy, słowniczek z analogiami „jak to wytłumaczyć innym” i plan spotkania na 45 minut.

Wystarczy otworzyć plik w przeglądarce. Slajdy przełącza się strzałkami albo przyciskami na dole.

Wersje do pobrania (17 slajdów, ta sama treść):

- [prezentacja/mikroszkolenie-ai.pptx](prezentacja/mikroszkolenie-ai.pptx) – PowerPoint, do edycji;
- [prezentacja/mikroszkolenie-ai.pdf](prezentacja/mikroszkolenie-ai.pdf) – PDF do wydruku lub wysłania.

## Spis treści

| Plik | Zawartość |
|---|---|
| [baza-wiedzy/01-firma.md](baza-wiedzy/01-firma.md) | Profil firmy, historia, dane rejestrowe, misja |
| [baza-wiedzy/02-kontakt.md](baza-wiedzy/02-kontakt.md) | Adres, telefony, e-mail, media społecznościowe |
| [baza-wiedzy/03-uslugi.md](baza-wiedzy/03-uslugi.md) | Usługi: wsparcie IT, infrastruktura, cyberbezpieczeństwo, audyty, analiza, wdrożenia |
| [baza-wiedzy/04-produkty.md](baza-wiedzy/04-produkty.md) | Produkty własne: flexiMES, CyMMeS, flexiTOOL, flexiVIEW, kolektor DT-IIOT |
| [baza-wiedzy/05-sprzet-i-partnerzy.md](baza-wiedzy/05-sprzet-i-partnerzy.md) | Dostawy sprzętu i oprogramowania, marki, partnerstwa |
| [baza-wiedzy/06-klienci-i-referencje.md](baza-wiedzy/06-klienci-i-referencje.md) | Klienci, referencje |
| [baza-wiedzy/07-faq.md](baza-wiedzy/07-faq.md) | Najczęstsze pytania i krótkie odpowiedzi |
| [baza-wiedzy/99-zrodla.md](baza-wiedzy/99-zrodla.md) | Źródła, metodologia, rozbieżności i luki |
| [data/dtech.json](data/dtech.json) | Najważniejsze dane w formacie JSON do wykorzystania maszynowego |

## Jak powstała baza

Stan danych: **3 grudnia 2026**.

Środowisko, w którym zbierano dane, nie miało bezpośredniego dostępu sieciowego do `d-tech.com.pl`. Dlatego treść pochodzi z **wyszukiwarki internetowej**. Wyszukiwarka zwraca zindeksowane fragmenty podstron d-tech.com.pl (wersji polskiej i angielskiej). Część danych pochodzi też z katalogów zewnętrznych: KRS (rejestr.io), Evoluma, aplikuj.pl, pkt.pl i GoWork.

Każdy fakt ma podane źródło. Opisy usług i produktów są streszczeniami, a nie pełnymi tekstami stron. Rozbieżności między źródłami opisuje plik [99-zrodla.md](baza-wiedzy/99-zrodla.md).

Do pełnego scrapingu strony trzeba dodać host `d-tech.com.pl` do dozwolonych domen środowiska. Bazę można wtedy uzupełnić o pełne treści podstron.

## Serwer MCP

W katalogu [mcp-server/](mcp-server/) jest lokalny serwer MCP „dtech-wiedza”. Udostępnia tę bazę w Claude Desktop jako:
- narzędzia: `szukaj`, `dane_firmy`, `kontakt`, `lista_uslug`, `lista_produktow`, `produkt`, `klienci_i_partnerzy`,
- zasoby (pliki bazy),
- prompt `porownaj_produkty`.

Instalacja i konfiguracja: [mcp-server/README.md](mcp-server/README.md).
