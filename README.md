# sortup.ch

Öffentliche Webseite der App **SortUp** (Landingpage, Anleitung, Rechtstexte). Statisch, ausgeliefert über
GitHub Pages mit eigener Domain (`CNAME`). Die HTML-Dateien werden von zwei kleinen Python-Skripten erzeugt
und mit eingecheckt, damit GitHub Pages ohne Build auskommt.

```
pip install markdown
python3 tools/build_site.py    # Startseite DE/EN/FR/IT, Anleitung, Kit, Sitemap, Suchindex, 404
python3 tools/build_legal.py   # Rechtstexte (siehe unten)
```

Hinweis: Dieses Repo ist inzwischen weiter als `website/` im App-Repo. Änderungen hier machen.

## Startseite und Sprachen

`index.html` ist die deutsche Quelle. `tools/build_site.py` erzeugt daraus statisch übersetzte Fassungen unter
`/en/`, `/fr/` und `/it/` (Wörterbuch `I18N` im `<script>` der Seite, gleiche Regeln wie im Browser). So hat jede
Sprache eine eigene URL, die Suchmaschinen indexieren können, verknüpft über `hreflang`.

- Den Kopf zwischen `<!-- head:start -->` und `<!-- head:end -->` (Titel, Beschreibung, Open Graph, hreflang,
  JSON-LD mit Organisation, App und FAQ) schreibt das Skript. Texte dafür stehen in `META` in `build_site.py`.
- Neuer Text auf der Startseite: im Deutschen schreiben und im `I18N`-Wörterbuch `"Deutsch": ["EN", "FR", "IT"]`
  ergänzen. Ein Textknoten = ein Eintrag (Links teilen den Satz in mehrere Einträge).
- `?lang=xx` und eine gespeicherte Wahl leiten von `/` auf die passende Sprache. Nach Browsersprache wird nicht
  umgeleitet, sondern oben ein Hinweis-Link gezeigt.
- FAQ-Einträge werden automatisch als `FAQPage`-Daten ausgegeben.

## Store-Links und Download-Bereich

SortUp ist seit Dezember 2026 im App Store und bei Google Play. Die Links stehen in `index.html` (Hero, FAQ, Bereich
`#laden`), in `tools/docs/<sprache>/start.md`, in `redeem/index.html` und als `STORE` in `build_site.py` (JSON-LD,
Smart App Banner). Auf dem Handy steht der passende Store zuerst, «App laden» in der Navigation geht direkt dorthin.
Der alte Anker `#warteliste` zeigt auf `#laden`. QR-Codes für Besucher am Computer: `assets/qr-<sprache>.svg`.
Store-Knöpfe sind die offiziellen Badges (`assets/badge-apple-*.svg`, `badge-google-*.png`), Grafik nicht verändern.
Preise stehen auf der Startseite (Stufen, FAQ) und in `tools/docs/<sprache>/plans.md`; bei Änderungen im Store nachführen.

## Besuche und Store-Klicks (`assets/besuch.js`)

Zählt Besuche und Klicks auf App Store und Google Play nach Quelle, ohne Cookies und ohne etwas auf dem Gerät zu
speichern. Die Function `besuch` (App-Repo, `functions/src/web/`) führt Tagessummen in Firestore, das Ergebnis steht in
der Montagsmail. Mehr erfassen nur nach Anpassung der Datenschutzerklärung.

- Links für Werbung und QR-Codes: `https://sortup.ch/?utm_source=flyer`, optional `&utm_campaign=messe-januar`.
  Nur Kleinbuchstaben, Ziffern, `-` und `_`, höchstens 30 Zeichen. Ohne Angabe zählt die Seite, von der jemand kommt.
- Die Quelle geht an die Store-Links weiter: Google Play als `referrer` (Play Console › Store-Leistung › UTM-Quelle),
  Apple als Kampagne `web-<quelle>` (App Store Connect › Analytics › Kampagnen). Apple zeigt eine
  Kampagne erst ab 5 Installationen. Das Provider-Token (`APPLE_PT`) ist bei allen Kampagnen gleich. Der Hinweis
  «Im App Store öffnen» in Safari läuft als Kampagne `web-banner`.
- `/redeem/` zählt nicht (`data-nicht-zaehlen`), es markiert nur die Links mit der Quelle `code`.
- Die QR-Codes `assets/qr-<sprache>.svg` für Besucher am Computer tragen `utm_source=computer`.

## Anleitung (`/docs/`)

Quelle: `tools/docs/<sprache>/<kapitel>.md`, Kapitel und Reihenfolge in `CHAPTERS` in `build_site.py`.
Kopfzeilen: `title`, `nav`, `icon` (Name eines Hortli-Icons), `mood` (Hortli-Stimmung), `card`, `desc`, `lead`.
In der deutschen Quelle zusätzlich `moods:` (eine Hortli-Stimmung pro `##`-Abschnitt, gilt für alle Sprachen): So
wechselt der kleine Hortli rechts im Inhaltsverzeichnis beim Scrollen. Querverweise auf Fachbegriffe setzt das
Skript selbst (Liste `XREF` in `build_site.py`, erster Treffer pro Seite); Stapel- und Stufen-Chips verlinken
automatisch auf «Stapel & Preise» bzw. «Stufen & Abos».

Bausteine im Markdown:

| Baustein | Wirkung |
|---|---|
| `[[r]]` `[[y]]` `[[g]]` `[[u]]` | Stapel-Chip Bulk / Lot / Einzeln / Preis fehlt in der Seitensprache |
| `[[pro]]` `[[biz]]` `[[free]]` | Stufen-Abzeichen |
| `[[su:name]]` | Hortli-Icon inline |
| `:::say tip` … `:::` | Hortli-Sprechblase (`tip`, `info`, `warn`, `pro`, `good`, `think`), optional Stimmung und `"Titel"` |
| `:::screen scanner "Bildunterschrift"` … `:::` | App-Mockup mit nummerierten Punkten. Jede Zeile `- .css-selektor \| Text`; Hortli zeigt nacheinander darauf. `l:`/`c:` vor dem Selektor setzt die Markierung links/mittig. |

Mockups: `scanner`, `home`, `pack`, `badges`, `offer` (von der Startseite) und `sessions`, `session`, `rarity`,
`settings`, `search`, `onboarding`, `plans` (`tools/docs/screens.js`). Texte der neuen Mockups übersetzt
`tools/docs/i18n.json`, Texte der Docs-Oberfläche `tools/docs/ui.json`.

`assets/kit.css` und `assets/kit.js` (Design-Tokens, Telefon-Mockup, Hortli, Icons, Screens, I18N) werden aus den
Bereichen `/* kit:start */ … /* kit:end */` in `index.html` erzeugt. Dort ändern, nicht in `assets/`.

## SEO

`robots.txt`, `sitemap.xml` (mit hreflang, vom Skript erzeugt), `site.webmanifest`, Icons (`favicon-32.png`,
`apple-touch-icon.png`, `icon-192/512.png`), `404.html`. Nach dem Deploy in der Google Search Console die Sitemap
`https://sortup.ch/sitemap.xml` einreichen.

## Rechtstexte (AGB, Datenschutz, Impressum) in DE/EN/FR/IT

Quelle sind die Markdown-Dateien in `legal/<sprache>/` (`agb.md`, `datenschutz.md`, `impressum.md`).
Massgebend ist Deutsch; EN/FR/IT sind Übersetzungen mit entsprechendem Hinweis. Nach jeder Änderung:

```
pip install markdown
python3 tools/build_legal.py
```

Das Skript schreibt `agb.html` usw. (Deutsch), `en/`, `fr/`, `it/` und die Kurz-URLs `/agb/`, `/datenschutz/`,
`/impressum/` (leiten in die Sprache aus `?lang=`, der gespeicherten Wahl oder dem Browser, sonst Deutsch).
Alle Sprachen müssen dieselben Überschriften in derselben Reihenfolge haben: Die Anker kommen aus der deutschen
Fassung (`{#id}` legt einen festen Anker fest), damit der Sprach-Umschalter den Abschnitt behält.

## Sprach-Umschalter

Gleicher Umschalter auf Startseite, Rechtstexten und Einlöse-Seite: Logik in `lang-switch.js`, Aussehen in
`tools/lang-switch.css` (das Build-Skript kopiert es zwischen die `lsw`-Marker in `index.html` und
`redeem/index.html`). Die Wahl wird als `sortup.lang` gespeichert; die Startseite versteht auch `?lang=de|en|fr|it`.

## Einlöse-Seite für Promo-Codes (`/redeem/`)

Für QR-Codes, die Promo-Codes verteilen. Die Seite liest den Code aus der Adresse, zeigt ihn gross mit
Kopier-Knopf und verlinkt direkt zum Einlösen.

```
https://sortup.ch/redeem/?code=ABCD1234
https://sortup.ch/redeem/?code=ABCD1234&store=android      # nur Google Play zeigen
https://sortup.ch/redeem/?code=ABCD1234&store=ios          # nur App Store zeigen
https://sortup.ch/redeem/?code=ABCD1234&lang=fr            # Sprache erzwingen (de, en, fr, it)
```

- Für QR-Codes die Adresse **mit Schrägstrich** (`/redeem/?code=…`) verwenden, dann gibt es keine Umleitung.
- Erlaubt sind Buchstaben, Zahlen und Bindestriche (4–40 Zeichen); alles andere zeigt das Eingabefeld.
- Google-Play-Promo-Codes und Apple-Angebotscodes sind verschiedene Codes. Pro QR-Code darum `store=` setzen.
- Google Play: «Einlösen» öffnet `https://play.google.com/redeem?code=…` (Code ist vorausgefüllt).
- App Store: `https://apps.apple.com/redeem?ctx=offercodes&id=6840055747&code=…` (Code ist vorausgefüllt). Abschalten:
  in `redeem/index.html` `IOS_LIVE = false` setzen.
- Die Seite schickt den Code nirgendwohin, setzt keine Cookies und ist für Suchmaschinen gesperrt (`noindex`).
