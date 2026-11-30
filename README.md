# sortup.ch

Öffentliche Webseite der App **SortUp** (Datenschutz, Impressum, Landingpage). Statisch, ohne Build,
ausgeliefert über GitHub Pages mit eigener Domain (`CNAME`).

Quelle ist der Ordner `website/` im privaten App-Repo; Änderungen dort machen und hierher übernehmen.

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
- App Store: vorbereitet (`https://apps.apple.com/redeem?ctx=offercodes&id=6840055747&code=…`), aber aus,
  bis SortUp im App Store ist. Einschalten: in `redeem/index.html` `IOS_LIVE = true` setzen.
- Die Seite schickt den Code nirgendwohin, setzt keine Cookies und ist für Suchmaschinen gesperrt (`noindex`).
