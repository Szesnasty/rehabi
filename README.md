# REH-Abi Fizjoterapia — strona internetowa

Nowoczesna, responsywna, zoptymalizowana pod SEO i konwersję telefoniczną strona
typu one-page dla gabinetu **REH-Abi Fizjoterapia Abigael Szeremeta** w Białymstoku.

## Struktura

```
index.html                  – strona główna (CSS i JS wbudowane inline dla szybkości)
polityka-prywatnosci.html   – polityka prywatności (RODO, noindex)
robots.txt                  – instrukcje dla robotów
sitemap.xml                 – mapa strony (tylko strona główna)
.htaccess                   – cache + kompresja (Apache/LiteSpeed)
build.py                    – wbudowuje zminifikowany CSS/JS do HTML
assets/
  css/styles.css            – ŹRÓDŁO stylów (edytuj tutaj, potem: python3 build.py)
  js/script.js              – ŹRÓDŁO skryptu (jw.)
  fonts/                    – Manrope self-hosted (RODO-friendly, subset PL)
  img/                      – zdjęcia WebP, favicon, og-image
```

**Ważne:** style i skrypt są wbudowane w HTML (zero blokujących żądań — szybsze
LCP na mobile). Po każdej edycji `assets/css/styles.css` lub `assets/js/script.js`
uruchom `python3 build.py` (wymaga Node/npx — używa esbuild do minifikacji).

## Jak uruchomić lokalnie

Po prostu otwórz `index.html` w przeglądarce (ścieżki są względne — działa
z dysku bez serwera).

## Publikacja

Wgraj całą zawartość katalogu na dowolny hosting statyczny (home.pl, nazwa.pl,
OVH, Netlify, Cloudflare Pages…). `.htaccess` włączy cache i kompresję na
typowych hostingach Apache/LiteSpeed.

### Indeksowanie w Google (WAŻNE dla wersji tymczasowej)

Żeby Google **nie zaindeksował** tymczasowego adresu (np. `github.io`) i nie osłabił
docelowej domeny, strona buduje się w dwóch trybach:

```bash
python3 build.py --staging      # wersja tymczasowa: noindex (github.io)
python3 build.py --production   # docelowa domena reh-abi.pl: index
```

Aktualnie repo jest w trybie **--staging** (`<meta name="robots" content="noindex, follow">`)
— strona na GitHub Pages jest widoczna dla ludzi, ale niewidoczna dla wyszukiwarki.
`robots.txt` celowo pozwala na crawl, żeby Google odczytał znacznik `noindex`
(sam `Disallow` nie gwarantuje wykluczenia z indeksu).

**Przed publikacją na własnej domenie** uruchom `python3 build.py --production`,
zacommituj i dopiero wtedy zgłoś stronę w Google Search Console.

### Po zakupie domeny — do podmiany

Wszędzie przyjęto adres `https://reh-abi.pl/`. Jeśli domena będzie inna, podmień w:

- `index.html` — `<link rel="canonical">`, tagi `og:*`, `twitter:*`, JSON-LD (`url`, `@id`, `image`),
- `polityka-prywatnosci.html` — `<link rel="canonical">`,
- `robots.txt` — adres sitemapy,
- `sitemap.xml` — adres `<loc>`,
- uruchom `python3 build.py --production` (przełącza `robots` na `index`).

## Zdjęcia i licencje

- `abigael-780.webp` — zdjęcie właścicielki (od klienta). **Upewnij się, że Abigael
  wyraża zgodę na publikację tego zdjęcia na stronie.**
- `cwiczenia-*.webp` — zdjęcie od klienta.
- `hero-*.webp` — stock z Unsplash (licencja Unsplash: darmowe użycie komercyjne,
  bez wymogu atrybucji). Docelowo najlepiej podmienić na zdjęcie z prawdziwego
  gabinetu — buduje dużo większe zaufanie.

## Rzeczy do zweryfikowania z właścicielką

1. **Lista usług** — potwierdzone źródłowo: fizjoterapia i suche igłowanie.
   Pozostałe karty (terapia manualna, rehabilitacja pourazowa, ortopedyczna,
   profilaktyka) to typowy zakres — do potwierdzenia.
2. **Cennik** — celowo brak cen; FAQ kieruje pytania o cenę na telefon (konwersja).
3. **Godziny otwarcia i adres** — zebrane z katalogów online (lipiec 2026):
   ul. Brukowa 24 lok. 56 (starsze wpisy podawały Mickiewicza 14 lok. 17) — potwierdź.
   Dane kontaktowe (adres, tel. 509 137 794, e-mail rehabigael@gmail.com) zweryfikowane
   z oficjalnym profilem na Facebooku.
6. **Instagram** — profil na Facebooku linkuje do Instagrama, ale handle nie jest
   publicznie widoczny. Podaj nazwę profilu, a dodam ikonę/link w kontakcie i stopce.
4. **Współrzędne geo** — po założeniu/przejęciu wizytówki Google Business Profile
   warto dodać do JSON-LD w `index.html` (obok `hasMap`) blok
   `"geo": {"@type": "GeoCoordinates", "latitude": …, "longitude": …}`
   z dokładnymi współrzędnymi z Google Maps.
5. **Opinie** — sygnał zaufania oparty na oficjalnym Facebooku (100% poleca, 24 opinie)
   oraz ZnanyLekarz (5,0/5). Cytaty to parafrazy prawdziwych opinii ze ZnanyLekarz.
   Jeśli pacjenci wyrażą zgodę, warto dodać imiona/inicjały i daty — wyglądają
   wtedy bardziej autentycznie. Nie wymyślaj ich.

## Po wdrożeniu (SEO — kolejność ma znaczenie)

1. **Google Business Profile** — załóż/przejmij wizytówkę, podaj adres strony.
   Dla lokalnego gabinetu to najważniejszy czynnik widoczności („map pack").
2. [Google Search Console](https://search.google.com/search-console) — dodaj
   domenę i zgłoś `sitemap.xml`.
3. Dodaj link do strony na Facebooku i w wizytówce ZnanyLekarz (spójny NAP:
   nazwa, adres, telefon wszędzie identyczne).
4. Sprawdź dane strukturalne (LocalBusiness/Physiotherapy + FAQPage) w
   [teście wyników rozszerzonych](https://search.google.com/test/rich-results).
5. Poproś zadowolonych pacjentów o opinie w Google — liczba i świeżość opinii
   mocno wpływa na pozycję lokalną.
