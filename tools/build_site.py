#!/usr/bin/env python3
"""Baut sortup.ch: Startseite in vier Sprachen, Anleitung (Docs), Kit, Sitemap, Suchindex.

    pip install markdown
    python3 tools/build_site.py          # danach optional: python3 tools/build_legal.py

Quellen
  index.html                 Startseite Deutsch. Texte für EN/FR/IT im Wörterbuch I18N (im <script>).
                             Der Kopf zwischen <!-- head:start/end --> wird hier erzeugt, nicht von Hand ändern.
  tools/docs/<sprache>/*.md  Anleitung, ein Kapitel pro Datei (Kopf mit title/nav/desc/lead/icon/mood)
  tools/docs/i18n.json       Übersetzungen der zusätzlichen Docs-Mockups (Schlüssel = deutscher Text)
  tools/docs/ui.json         Texte der Docs-Oberfläche pro Sprache
  tools/docs/screens.js, docs.js, docs.css

Ausgabe
  index.html (Kopf, Umschalter, JSON-LD), en/index.html, fr/index.html, it/index.html
  docs/…, en/docs/…, fr/docs/…, it/docs/…, 404.html
  assets/kit.css, assets/kit.js   (aus den /* kit:start */…/* kit:end */-Bereichen der Startseite)
  assets/docs.css, assets/docs.js, assets/search-<sprache>.json
  sitemap.xml

Sprachseiten: Die Startseite wird pro Sprache statisch übersetzt (gleiche Regeln wie trNode() im Browser:
Textknoten ausserhalb von script/style/svg/[data-noi18n] plus placeholder/aria-label/title/alt).
Damit sieht jede Suchmaschine jede Sprache unter eigener URL, mit hreflang verknüpft.
"""
import datetime as dt
import html
import json
import re
import sys
import unicodedata
from html.parser import HTMLParser
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://sortup.ch"
LANGS = ["de", "en", "fr", "it"]
LANG_NAMES = {"de": "Deutsch", "en": "English", "fr": "Français", "it": "Italiano"}
HTML_LANG = {"de": "de-CH", "en": "en", "fr": "fr-CH", "it": "it-CH"}
OG_LOCALE = {"de": "de_CH", "en": "en_GB", "fr": "fr_CH", "it": "it_CH"}
LI = {"en": 0, "fr": 1, "it": 2}
DOCS_DIR = ROOT / "tools" / "docs"
CHAPTERS = ["start", "scanner", "piles", "sessions", "packs", "buying", "game", "plans", "data", "help"]
TODAY = dt.date.today().isoformat()
IOS_APP_ID = "6840055747"
APPLE_PT = "129882990"  # Provider-Token für Kampagnen (App Store Connect › Analyse), auch in assets/besuch.js
STORE = {"ios": f"https://apps.apple.com/ch/app/sortup/id{IOS_APP_ID}",
         "android": "https://play.google.com/store/apps/details?id=ch.sortup.scanner"}  # auch in index.html und tools/docs/*/start.md

sys.path.insert(0, str(ROOT / "tools"))
from build_legal import switcher, LSW_CSS  # noqa: E402  (gleicher Sprach-Umschalter wie die Rechtstexte)

META = {
    "de": dict(
        title="SortUp: Sammelkarten blitzschnell nach Wert sortieren",
        desc="Handy über die Karte halten, SortUp liest Set-Code oder Kartennummer und zeigt sofort den Stapel: Bulk, Lot oder Einzeln. Für Yu-Gi-Oh! und Pokémon TCG. Deine Sammlung bleibt auf deinem Handy.",
        og_title="SortUp: Sortier deinen Hort. Blitzschnell.",
        og_desc="Sammelkarten per Kamera nach Wert sortieren: Bulk, Lot oder Einzeln. Für Yu-Gi-Oh! und Pokémon. Jetzt gratis im App Store und bei Google Play.",
        og_alt="SortUp: Hortli, der kleine Hort-Drache, neben dem Scanner mit dem Ergebnis «Einzeln»",
        app_desc="App zum Vorsortieren von Sammelkarten: Die Kamera liest Set-Code oder Kartennummer, SortUp kennt den Marktpreis und zeigt sofort den Stapel Bulk, Lot oder Einzeln. Für Yu-Gi-Oh! und Pokémon TCG, offline, ohne Konto.",
        features=["Dauerscan ohne Antippen", "Drei Stapel nach Wert: Bulk, Lot, Einzeln", "Preise in CHF, EUR oder USD", "Sitzungen mit Zielmenge", "Pack-Opening mit Gewinn pro Pack", "Ankaufs-Modus mit Angebot in Sekunden", "CSV-Export", "Spielmodus mit Hortli, XP und Abzeichen", "Läuft offline, kein Konto"],
    ),
    "en": dict(
        title="SortUp – Sort trading cards by value in a flash",
        desc="Hold your phone over the card: SortUp reads the set code or card number and instantly shows the pile – Bulk, Lot or Single. For Yu-Gi-Oh! and Pokémon TCG. Your collection stays on your phone.",
        og_title="SortUp – Sort your hoard. In a flash.",
        og_desc="Sort trading cards by value with your camera: Bulk, Lot or Single. For Yu-Gi-Oh! and Pokémon. Free now in the App Store and on Google Play.",
        og_alt="SortUp: Hortli, the little hoard dragon, next to the scanner showing «Single»",
        app_desc="App for pre-sorting trading cards: the camera reads the set code or card number, SortUp knows the market price and instantly shows the pile – Bulk, Lot or Single. For Yu-Gi-Oh! and Pokémon TCG, offline, no account.",
        features=["Continuous scanning without tapping", "Three piles by value: Bulk, Lot, Single", "Prices in CHF, EUR or USD", "Sessions with target quantity", "Pack opening with profit per pack", "Buy mode with an offer in seconds", "CSV export", "Game mode with Hortli, XP and badges", "Works offline, no account"],
    ),
    "fr": dict(
        title="SortUp – Trier ses cartes à collectionner par valeur en un éclair",
        desc="Tiens ton téléphone au-dessus de la carte : SortUp lit le code de set ou le numéro et affiche aussitôt la pile – Bulk, Lot ou Unité. Pour Yu-Gi-Oh! et Pokémon TCG. Ta collection reste sur ton téléphone.",
        og_title="SortUp – Trie ton trésor. En un éclair.",
        og_desc="Trier ses cartes par valeur avec la caméra : Bulk, Lot ou Unité. Pour Yu-Gi-Oh! et Pokémon. Gratuit sur l’App Store et Google Play.",
        og_alt="SortUp : Hortli, le petit dragon gardien de trésor, à côté du scanner affichant «Unité»",
        app_desc="App pour pré-trier ses cartes à collectionner : la caméra lit le code de set ou le numéro, SortUp connaît le prix du marché et affiche aussitôt la pile Bulk, Lot ou Unité. Pour Yu-Gi-Oh! et Pokémon TCG, hors ligne, sans compte.",
        features=["Scan continu sans toucher l’écran", "Trois piles selon la valeur : Bulk, Lot, Unité", "Prix en CHF, EUR ou USD", "Sessions avec quantité visée", "Ouverture de packs avec gain par pack", "Mode rachat avec offre en quelques secondes", "Export CSV", "Mode jeu avec Hortli, XP et badges", "Fonctionne hors ligne, sans compte"],
    ),
    "it": dict(
        title="SortUp – Ordina le carte collezionabili per valore in un lampo",
        desc="Tieni il telefono sopra la carta: SortUp legge il codice del set o il numero e mostra subito la pila – Bulk, Lotto o Singola. Per Yu-Gi-Oh! e Pokémon TCG. La tua collezione resta sul tuo telefono.",
        og_title="SortUp – Smista il tuo tesoro. In un lampo.",
        og_desc="Smista le carte collezionabili per valore con la fotocamera: Bulk, Lotto o Singola. Per Yu-Gi-Oh! e Pokémon. Ora gratis su App Store e Google Play.",
        og_alt="SortUp: Hortli, il piccolo drago del tesoro, accanto allo scanner con il risultato «Singola»",
        app_desc="App per smistare le carte collezionabili: la fotocamera legge il codice del set o il numero, SortUp conosce il prezzo di mercato e mostra subito la pila Bulk, Lotto o Singola. Per Yu-Gi-Oh! e Pokémon TCG, offline, senza account.",
        features=["Scansione continua senza toccare", "Tre pile per valore: Bulk, Lotto, Singola", "Prezzi in CHF, EUR o USD", "Sessioni con quantità obiettivo", "Apertura buste con guadagno per busta", "Modalità acquisto con offerta in pochi secondi", "Esportazione CSV", "Modalità gioco con Hortli, XP e distintivi", "Funziona offline, senza account"],
    ),
}
SWITCH_LABEL = {"de": "Sprache wählen", "en": "Choose language", "fr": "Choisir la langue", "it": "Scegli la lingua"}


def home_url(lang):
    return "/" if lang == "de" else f"/{lang}/"


def docs_url(lang, chap="index"):
    base = "/docs/" if lang == "de" else f"/{lang}/docs/"
    return base if chap == "index" else f"{base}{chap}/"


def esc(s):
    return html.escape(s, quote=True)


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>"


def alternates(url_of):
    out = [f'<link rel="alternate" hreflang="{HTML_LANG[l] if l != "en" else "en"}" href="{SITE}{url_of(l)}">' for l in LANGS]
    out.append(f'<link rel="alternate" hreflang="x-default" href="{SITE}{url_of("de")}">')
    return "\n".join(out)


def icons():
    return ('<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
            '<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">\n'
            '<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n'
            '<link rel="manifest" href="/site.webmanifest">\n'
            '<link rel="preload" href="/fonts/Nunito-Black.woff2" as="font" type="font/woff2" crossorigin>\n'
            '<link rel="preload" href="/fonts/Nunito-Bold.woff2" as="font" type="font/woff2" crossorigin>')


def head_common(lang, title, desc, url, og_title=None, og_desc=None, og_alt=None, og_type="website", url_of=None):
    m = META[lang]
    alts = [f'<meta property="og:locale:alternate" content="{OG_LOCALE[l]}">' for l in LANGS if l != lang]
    return f"""<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#0F1020">
<meta name="color-scheme" content="dark">
<meta name="apple-itunes-app" content="app-id={IOS_APP_ID}, affiliate-data=pt={APPLE_PT}&amp;ct=web-banner&amp;mt=8">
<link rel="canonical" href="{SITE}{url}">
{alternates(url_of)}
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="SortUp">
<meta property="og:title" content="{esc(og_title or title)}">
<meta property="og:description" content="{esc(og_desc or desc)}">
<meta property="og:url" content="{SITE}{url}">
<meta property="og:locale" content="{OG_LOCALE[lang]}">
{chr(10).join(alts)}
<meta property="og:image" content="{SITE}/og-image.jpg?v=2">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(og_alt or m['og_alt'])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(og_title or title)}">
<meta name="twitter:description" content="{esc(og_desc or desc)}">
<meta name="twitter:image" content="{SITE}/og-image.jpg?v=2">
{icons()}"""


def org():
    return {"@type": "Organization", "@id": f"{SITE}/#org", "name": "SortUp", "url": f"{SITE}/",
            "logo": {"@type": "ImageObject", "url": f"{SITE}/icon-512.png", "width": 512, "height": 512},
            "email": "support@sortup.ch", "areaServed": "CH"}


def app_ld(lang):
    m = META[lang]
    return {"@type": "MobileApplication", "@id": f"{SITE}/#app", "name": "SortUp", "url": f"{SITE}{home_url(lang)}",
            "description": m["app_desc"], "applicationCategory": "UtilitiesApplication",
            "operatingSystem": "iOS, Android", "inLanguage": ["de", "en", "fr", "it"],
            "image": f"{SITE}/og-image.jpg?v=2", "publisher": {"@id": f"{SITE}/#org"},
            "featureList": m["features"],
            "installUrl": list(STORE.values()), "sameAs": list(STORE.values()),
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "CHF", "description": {
                "de": "Gratis mit 100 Scans alle 7 Tage; Pro und Business als Abo",
                "en": "Free with 100 scans every 7 days; Pro and Business as a subscription",
                "fr": "Gratuit avec 100 scans tous les 7 jours ; Pro et Business en abonnement",
                "it": "Gratis con 100 scansioni ogni 7 giorni; Pro e Business in abbonamento"}[lang]}}


# ---------------------------------------------------------------- Startseite
class TextScanner(HTMLParser):
    """Sammelt Textknoten und Start-Tags mit Positionen im Original (für exakte Ersetzung)."""
    SKIP = {"script", "style", "svg", "noscript"}
    VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}

    def __init__(self, src):
        super().__init__(convert_charrefs=True)
        self.src = src
        self.starts = [0]
        for line in src.split("\n")[:-1]:
            self.starts.append(self.starts[-1] + len(line) + 1)
        self.stack = []  # (tag, skip)
        self.texts = []  # (start, end)
        self.tags = []   # (start, end, attrs)

    def off(self):
        ln, col = self.getpos()
        return self.starts[ln - 1] + col

    def skipping(self):
        return any(s for _, s in self.stack)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        raw = self.get_starttag_text()
        start = self.off()
        if not self.skipping():
            self.tags.append((start, start + len(raw), a))
        if tag not in self.VOID and not raw.endswith("/>"):
            self.stack.append((tag, tag in self.SKIP or "data-noi18n" in a))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        if self.skipping() or not data.strip():
            return
        start = self.off()
        end = self.src.find("<", start)
        self.texts.append((start, end if end >= 0 else len(self.src)))


def translate_html(src, d, lang):
    i = LI[lang]
    sc = TextScanner(src)
    sc.feed(src)
    sc.close()
    reps = []
    for s, e in sc.texts:
        raw = src[s:e]
        key = re.sub(r"\s+", " ", html.unescape(raw)).strip()
        v = d.get(key)
        if not v:
            continue
        new = (" " if re.match(r"\s", raw) else "") + esc(v[i]).replace("&#x27;", "’") + (" " if re.search(r"\s$", raw) else "")
        reps.append((s, e, new))
    for s, e, a in sc.tags:
        raw = src[s:e]
        new = raw
        for attr in ("placeholder", "aria-label", "title", "alt"):
            val = a.get(attr)
            if val and val in d:
                new = re.sub(rf'({attr}=")([^"]*)(")', lambda m: m.group(1) + esc(d[val][i]) + m.group(3), new, count=1)
        if new != raw:
            reps.append((s, e, new))
    out, last = [], 0
    for s, e, new in sorted(reps):
        if s < last:
            continue
        out.append(src[last:s])
        out.append(new)
        last = e
    out.append(src[last:])
    return "".join(out), len(reps)


def i18n_dict(src):
    i = src.index("const I18N = ") + len("const I18N = ")
    j = src.index(";\n", i)
    return json.loads(src[i:j])


def faq_pairs(page):
    sec = page[page.index('<section id="faq"'):]
    sec = sec[:sec.index("</section>")]
    strip = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()
    more = lambda a: re.sub(r'\s*<a href="docs/[^"]*">[^<]*</a>\.\s*$', "", a)  # «Mehr dazu …» gehört nicht in die Antwort
    return [(strip(q), strip(more(a))) for q, a in re.findall(r"<summary>(.*?)</summary><p>(.*?)</p>", sec, re.S)]


def build_home():
    p = ROOT / "index.html"
    de_src = p.read_text(encoding="utf-8")
    d = i18n_dict(de_src)
    for lang in LANGS:
        m = META[lang]
        s = de_src
        head = head_common(lang, m["title"], m["desc"], home_url(lang), m["og_title"], m["og_desc"], url_of=home_url)
        s = re.sub(r"<!-- head:start -->.*?<!-- head:end -->", lambda _: f"<!-- head:start -->\n{head}\n<!--ld-->\n<!-- head:end -->", s, count=1, flags=re.S)
        s = re.sub(r'<html lang="[^"]*"[^>]*>', f'<html lang="{HTML_LANG[lang]}" data-lang="{lang}">', s, count=1)
        sw = switcher(lang, {l: home_url(l) for l in LANGS}, SWITCH_LABEL[lang], extra_attr=" data-noi18n")
        s, n = re.subn(r'<div class="lsw" data-noi18n>.*?</ul></div>', lambda _: sw, s, count=1, flags=re.S)
        assert n == 1, "Umschalter in index.html nicht gefunden"
        if lang != "de":
            s, n = translate_html(s, d, lang)
            s = re.sub(r"/assets/(qr|badge-apple|badge-google)-de\.", rf"/assets/\1-{lang}.", s)
            print(f"  {lang}: {n} Texte übersetzt")
        faq = faq_pairs(s)
        graph = [org(),
                 {"@type": "WebSite", "@id": f"{SITE}/#site", "url": f"{SITE}/", "name": "SortUp", "inLanguage": HTML_LANG[lang], "publisher": {"@id": f"{SITE}/#org"}},
                 app_ld(lang),
                 {"@type": "FAQPage", "@id": f"{SITE}{home_url(lang)}#faq", "inLanguage": HTML_LANG[lang],
                  "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]
        s = s.replace("<!--ld-->", ld({"@context": "https://schema.org", "@graph": graph}), 1)
        out = ROOT / ("index.html" if lang == "de" else f"{lang}/index.html")
        out.parent.mkdir(exist_ok=True)
        out.write_text(s, encoding="utf-8")
    return d


# ---------------------------------------------------------------- Kit
def build_kit():
    s = (ROOT / "index.html").read_text(encoding="utf-8")
    css_part = s[s.index("<style>"):s.index("</style>")]
    js_part = s[s.index("</style>"):]
    grab = lambda t: "\n".join(m.strip("\n") for m in re.findall(r"/\* kit:start \*/(.*?)/\* kit:end \*/", t, re.S))
    banner = "/* Automatisch aus index.html erzeugt (tools/build_site.py) – dort ändern, nicht hier. */\n"
    (ROOT / "assets").mkdir(exist_ok=True)
    (ROOT / "assets" / "kit.css").write_text(banner + grab(css_part) + "\n" + LSW_CSS, encoding="utf-8")
    kit_js = grab(js_part)
    kit_js = kit_js.replace("\nmountSu();\n", "\n")  # Docs mounten selbst
    (ROOT / "assets" / "kit.js").write_text(banner + kit_js + "\n", encoding="utf-8")
    (ROOT / "assets" / "docs.css").write_text(banner.replace("index.html", "tools/docs/docs.css") + (DOCS_DIR / "docs.css").read_text(encoding="utf-8"), encoding="utf-8")
    docs_i18n = json.loads((DOCS_DIR / "i18n.json").read_text(encoding="utf-8"))
    js = (banner.replace("index.html", "tools/docs/") +
          "window.DOCS_I18N = " + json.dumps(docs_i18n, ensure_ascii=False) + ";\n" +
          (DOCS_DIR / "screens.js").read_text(encoding="utf-8") + "\n" + (DOCS_DIR / "docs.js").read_text(encoding="utf-8"))
    (ROOT / "assets" / "docs.js").write_text(js, encoding="utf-8")


# ---------------------------------------------------------------- Docs
def slug(s):
    s = s.lower().replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def front(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    meta = {}
    for line in m.group(1).splitlines():
        k, _, v = line.partition(":")
        meta[k.strip()] = v.strip()
    return meta, text[m.end():]


def inline_codes(t, ui):
    t = re.sub(r"\[\[(r|y|g|u)\]\]", lambda m: f'<span class="pile {m.group(1)}">{ui["piles"][m.group(1)]}</span>', t)
    t = re.sub(r"\[\[(pro|biz|free)\]\]", lambda m: f'<span class="lvl {m.group(1)}">{ui["lvl"][m.group(1)]}</span>', t)
    t = re.sub(r"\[\[su:([a-z0-9-]+)\]\]", r'<i class="su" data-su="\1"></i>', t)
    return t


def md(t, lang):
    if lang == "fr":
        t = re.sub(r" ([:;!?»])", " \\1", t).replace("« ", "« ")
    return markdown.markdown(t, extensions=["tables", "attr_list", "sane_lists"], output_format="html")


def md_inline(t, lang):
    h = md(t, lang).strip()
    return re.sub(r"^<p>(.*)</p>$", r"\1", h, flags=re.S)


SAY_MOOD = {"tip": "happy", "info": "wow", "warn": "sad", "pro": "excited", "good": "excited", "think": "thinking"}


def render_blocks(body, lang, ui):
    blocks = []

    def say(m):
        kind, rest, inner = m.group(1), (m.group(2) or "").strip(), m.group(3)
        mood = rest.split()[0] if rest and not rest.startswith('"') else SAY_MOOD.get(kind, "happy")
        tm = re.search(r'"([^"]+)"', rest)
        title = tm.group(1) if tm else ui["say"].get(kind, "")
        crown = " data-crown" if kind == "pro" else ""
        cls = "warn" if kind == "warn" else kind if kind in ("tip", "info", "pro", "good") else "tip"
        h = (f'<aside class="say {cls}"><span data-hortli="{mood}" data-nocard{crown}></span><div class="bub">'
             f'<b class="t">{esc(title)}</b>{md(inner.strip(), lang)}</div></aside>')
        blocks.append(h)
        return f"\n\n@@B{len(blocks) - 1}@@\n\n"

    def screen(m):
        name, cap, inner = m.group(1), (m.group(2) or "").strip().strip('"'), m.group(3)
        lis = []
        for line in inner.strip().splitlines():
            line = line.strip()
            if not line.startswith("- "):
                continue
            sel, _, txt = line[2:].partition("|")
            sel = sel.strip()
            at = "r"
            if re.match(r"^[lcr]:", sel):
                at, sel = sel[0], sel[2:]
            lis.append(f'<li data-target="{esc(sel)}" data-at="{at}"><span>{md_inline(txt.strip(), lang)}</span></li>')
        figcap = f"<figcaption>{esc(cap)}</figcaption>" if cap else ""
        h = (f'<figure class="shot"><div class="stage"><div class="pointer"><span data-hortli="excited" data-point data-nocard></span></div>'
             f'<div class="phone" role="img" aria-label="{esc(ui["mock"])}"><div class="island"></div><div class="screen" data-screen="{name}"></div></div></div>'
             f'<ol class="legend">{"".join(lis)}</ol>{figcap}</figure>')
        blocks.append(h)
        return f"\n\n@@B{len(blocks) - 1}@@\n\n"

    body = re.sub(r"^:::say (\w+)([^\n]*)\n(.*?)^:::\s*$", say, body, flags=re.S | re.M)
    body = re.sub(r"^:::screen (\w+)([^\n]*)\n(.*?)^:::\s*$", screen, body, flags=re.S | re.M)
    return body, blocks


# Querverweise: Begriff → (Kapitel, Nummer des h2-Abschnitts; None = Kapitelanfang). Der erste Treffer pro Seite
# wird verlinkt, nie auf das eigene Kapitel, nie in Überschriften, Links, Code oder Screen-Legenden.
XREF = {
    "de": [("Rarity-Tap", "piles", 3), ("Stapel-Grenzen", "piles", 1), ("Genau hinschauen", "piles", 4), ("Neu bewerten", "piles", 8),
           ("Kartendaten", "piles", 7), ("Cardmarket", "piles", 2), ("aktive Sitzung", "sessions", 0), ("Zielmenge", "sessions", 2),
           ("CSV", "sessions", 5), ("Pack-Opening", "packs", None), ("Ankaufs-Modus", "buying", None), ("Spielmodus", "game", None),
           ("Tool-Modus", "game", 5), ("Wochenziel", "game", 3), ("Streak-Schutz", "game", 3), ("Abzeichen", "game", 4),
           ("Datensicherung", "data", 1), ("Set-Code", "scanner", 2), ("Vibration pro Stapel", "scanner", 5),
           ("Bildschirm drehen", "scanner", 6), ("Käufe wiederherstellen", "plans", 4), ("Aktionscode", "plans", 3), ("Scanner", "scanner", None), ("Sitzung", "sessions", None), ("Einstellungen", "data", 3)],
    "en": [("rarity tap", "piles", 3), ("pile thresholds", "piles", 1), ("take a closer look", "piles", 4), ("revalue", "piles", 8),
           ("card data", "piles", 7), ("Cardmarket", "piles", 2), ("active session", "sessions", 0), ("target quantity", "sessions", 2),
           ("CSV", "sessions", 5), ("pack opening", "packs", None), ("buy mode", "buying", None), ("game mode", "game", None),
           ("tool mode", "game", 5), ("weekly goal", "game", 3), ("streak shield", "game", 3), ("badges", "game", 4),
           ("backup", "data", 1), ("set code", "scanner", 2), ("vibration per pile", "scanner", 5),
           ("rotate screen", "scanner", 6), ("restore purchases", "plans", 4), ("promo code", "plans", 3), ("scanner", "scanner", None), ("session", "sessions", None), ("settings", "data", 3)],
    "fr": [("rarity tap", "piles", 3), ("seuils des piles", "piles", 1), ("regarde de plus près", "piles", 4), ("réévaluer", "piles", 8),
           ("données de cartes", "piles", 7), ("Cardmarket", "piles", 2), ("session active", "sessions", 0), ("quantité visée", "sessions", 2),
           ("CSV", "sessions", 5), ("ouverture de pack", "packs", None), ("mode rachat", "buying", None), ("mode jeu", "game", None),
           ("mode outil", "game", 5), ("objectif hebdo", "game", 3), ("bouclier de série", "game", 3), ("badges", "game", 4),
           ("sauvegarde", "data", 1), ("code de set", "scanner", 2), ("vibration par pile", "scanner", 5),
           ("tourner l’écran", "scanner", 6), ("restaurer les achats", "plans", 4), ("code promo", "plans", 3), ("le scanner", "scanner", None), ("session", "sessions", None), ("réglages", "data", 3)],
    "it": [("rarity tap", "piles", 3), ("soglie delle pile", "piles", 1), ("guarda meglio", "piles", 4), ("rivaluta", "piles", 8),
           ("dati delle carte", "piles", 7), ("Cardmarket", "piles", 2), ("sessione attiva", "sessions", 0), ("quantità obiettivo", "sessions", 2),
           ("CSV", "sessions", 5), ("apertura buste", "packs", None), ("modalità acquisto", "buying", None), ("modalità gioco", "game", None),
           ("modalità strumento", "game", 5), ("obiettivo settimanale", "game", 3), ("scudo della serie", "game", 3), ("distintivi", "game", 4),
           ("backup", "data", 1), ("codice del set", "scanner", 2), ("vibrazione per pila", "scanner", 5),
           ("ruota lo schermo", "scanner", 6), ("ripristina acquisti", "plans", 4), ("codice promozionale", "plans", 3), ("scanner", "scanner", None), ("sessione", "sessions", None), ("impostazioni", "data", 3)],
}
SKIP_TAGS = {"a", "h1", "h2", "h3", "code", "figure", "th", "button"}


def link_doc(h, lang, chap, tocs, ui):
    """Stapel-/Stufen-Chips verlinken und Begriffe einmal pro Seite als Querverweis setzen."""
    def target(c, idx):
        if c not in tocs:
            return None
        if idx is None:
            return docs_url(lang, c)
        t = tocs[c]
        return docs_url(lang, c) + "#" + t[idx][0] if idx < len(t) else None
    parts = re.split(r"(<[^>]+>)", h)
    stack, used, out = [], set(), []
    terms = [(t, c, i) for t, c, i in XREF[lang] if c != chap]
    pile_url = None if chap == "piles" else target("piles", 0)
    lvl_url = None if chap == "plans" else target("plans", 0)
    for part in parts:
        if part.startswith("<"):
            m = re.match(r"<(/?)([a-zA-Z0-9]+)", part)
            if m and not part.endswith("/>"):
                tag = m.group(2).lower()
                if m.group(1) and tag == "span" and stack and stack[-1] == "a-chip":
                    stack.pop()
                    part = "</a>"
                elif m.group(1):
                    if tag in stack:
                        while stack and stack.pop() != tag:
                            pass
                elif tag not in ("br", "img", "input", "hr", "meta", "link"):
                    stack.append(tag)
            # Chip-Spans ausserhalb von Screens/Links zu Links machen
            inside = any(t in SKIP_TAGS for t in stack[:-1])
            pm = re.match(r'<span class="(pile [rygu]|lvl (?:pro|biz|free))">$', part)
            if pm and not inside:
                url = pile_url if pm.group(1).startswith("pile") else lvl_url
                if url:
                    stack[-1] = "a-chip"
                    part = f'<a class="{pm.group(1)}" href="{url}">'
            out.append(part)
            continue
        if not any(t in SKIP_TAGS or t == "a-chip" for t in stack):
            for t, c, i in terms:
                if t in used:
                    continue
                url = target(c, i)
                if not url:
                    continue
                rx = re.compile(r"(?<![\w-])(" + re.escape(t) + r")(?![\w-])", re.I)
                mm = rx.search(part)
                if mm:
                    used.add(t)
                    part = part[:mm.start()] + f'<a class="xref" href="{url}">{mm.group(1)}</a>' + part[mm.end():]
                    break  # ein Link pro Textstück reicht
        out.append(part)
    return "".join(out)


APP = json.loads((ROOT / "tools" / "app_constants.json").read_text(encoding="utf-8"))


def app_values(text):
    """{{name}} durch Zahlen aus der App ersetzen (tools/app_constants.json, siehe sync_app_constants.py)."""
    def rep(m):
        if m.group(1) not in APP:
            raise SystemExit(f"unbekannter App-Wert: {{{{{m.group(1)}}}}}")
        return str(APP[m.group(1)])
    return re.sub(r"\{\{([a-z0-9_]+)\}\}", rep, text)


def render_doc(text, lang, ui):
    meta, body = front(app_values(text))
    body = inline_codes(body, ui)
    body, blocks = render_blocks(body, lang, ui)
    h = md(body, lang)
    for i, b in enumerate(blocks):
        h = h.replace(f"<p>@@B{i}@@</p>", b)
    h = h.replace("<table>", '<div class="tbl"><table>').replace("</table>", "</table></div>")
    toc, seen = [], set()

    def head(m):
        tag, inner = m.group(1), m.group(2)
        hid = slug(re.sub("<[^>]+>", "", html.unescape(inner)))
        while hid in seen:
            hid += "-2"
        seen.add(hid)
        if tag == "h2":
            toc.append((hid, re.sub("<[^>]+>", "", inner)))
        return f'<{tag} id="{hid}"><a class="anc" href="#{hid}" aria-hidden="true">#</a>{inner}</{tag}>'
    h = re.sub(r"<(h[23])>(.*?)</\1>", head, h, flags=re.S)
    return meta, h, toc


def plain(h):
    h = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", h, flags=re.S)
    h = re.sub(r'<ol class="legend">', " ", h)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


def docs_page(lang, chap, meta, body, toc, chapters, ui, moods=()):
    url = docs_url(lang, chap)
    is_index = chap == "index"
    title = meta["title"] + ("" if is_index else f" – {ui['docs']}") + " – SortUp" if not is_index else meta.get("seo_title", meta["title"])
    sw = switcher(lang, {l: docs_url(l, chap) for l in LANGS}, SWITCH_LABEL[lang])
    nav_items = []
    for i, (c, cm) in enumerate(chapters):
        cur = ' aria-current="page"' if c == chap else ""
        nav_items.append(f'<li><a href="{docs_url(lang, c)}"{cur}><i class="su" data-su="{cm["icon"]}"></i>{esc(cm["nav"])}'
                         + (f'<span class="nr">{i:02d}</span>' if i else "") + "</a></li>")
    idx = [c for c, _ in chapters].index(chap)
    pager = ""
    if not is_index:
        prev = chapters[idx - 1] if idx > 0 else None
        nxt = chapters[idx + 1] if idx + 1 < len(chapters) else None
        pager = '<nav class="pager" aria-label="' + esc(ui["pager"]) + '">'
        if prev:
            pager += f'<a href="{docs_url(lang, prev[0])}"><small>← {esc(ui["prev"])}</small><b>{esc(prev[1]["nav"])}</b></a>'
        if nxt:
            pager += f'<a class="next" href="{docs_url(lang, nxt[0])}"><small>{esc(ui["next"])} →</small><b>{esc(nxt[1]["nav"])}</b></a>'
        pager += "</nav>"
    toc_html = ""
    if len(toc) > 1:
        toc_html = (f'<aside class="toc" aria-label="{esc(ui["onpage"])}"><h6>{esc(ui["onpage"])}</h6><ol>'
                    + "".join(f'<li><a href="#{i}" data-mood="{moods[k] if k < len(moods) else meta.get("mood2", "idle")}">{t}</a></li>' for k, (i, t) in enumerate(toc))
                    + f'</ol><div class="mini"><span data-hortli="{moods[0] if moods else meta.get("mood2", "idle")}" data-nocard class="poke-me"></span></div></aside>')
    crumbs = [("SortUp", home_url(lang)), (ui["docs"], docs_url(lang))] + ([] if is_index else [(meta["nav"], url)])
    crumb_html = " › ".join(f'<a href="{u}">{esc(t)}</a>' for t, u in crumbs[:-1]) + f" › <span>{esc(crumbs[-1][0])}</span>"
    graph = [org(),
             {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": t, "item": SITE + u} for i, (t, u) in enumerate(crumbs)]},
             {"@type": "TechArticle" if not is_index else "CollectionPage", "headline": meta["title"], "description": meta["desc"],
              "inLanguage": HTML_LANG[lang], "url": SITE + url, "dateModified": TODAY, "image": f"{SITE}/og-image.jpg?v=2",
              "publisher": {"@id": f"{SITE}/#org"}, "about": {"@type": "MobileApplication", "@id": f"{SITE}/#app", "name": "SortUp"},
              "isPartOf": {"@type": "WebSite", "@id": f"{SITE}/#site", "name": "SortUp", "url": f"{SITE}/"}}]
    if is_index:
        cards = "".join(
            f'<a class="gcard" href="{docs_url(lang, c)}"><span class="nr">{i:02d}</span><i class="su" data-su="{cm["icon"]}"></i>'
            f'<b>{esc(cm["nav"])}</b><small>{esc(cm["card"])}</small></a>'
            for i, (c, cm) in enumerate(chapters) if c != "index")
        art = (f'<div class="crumbs">{crumb_html}</div>'
               f'<div class="dhero"><div><div class="ahead" style="margin:0"><span class="kick"><i class="su" data-su="notizbuch"></i>{esc(ui["docs"])}</span></div>'
               f'<h1>{esc(meta["title"])}</h1><p class="lead">{meta["lead"]}</p></div>'
               f'<span data-hortli="excited" data-nocard class="poke-me"></span></div>'
               f'<div class="grid">{cards}</div><div class="prose">{body}</div>')
    else:
        art = (f'<div class="crumbs">{crumb_html}</div>'
               f'<div class="ahead"><span data-hortli="{meta.get("mood", "happy")}" data-nocard></span><div>'
               f'<span class="kick"><i class="su" data-su="{meta["icon"]}"></i>{esc(ui["chapter"])} {idx:02d}</span>'
               f'<h1>{esc(meta["title"])}</h1></div></div><p class="lead">{meta["lead"]}</p>'
               f'<div class="prose">{body}</div>{pager}')
    head = head_common(lang, title, meta["desc"], url, og_title=meta["title"] + " – SortUp", og_type="article",
                       url_of=lambda l: docs_url(l, chap))
    ui_js = json.dumps({"pokes": ui["pokes"], "nohit": ui["nohit"], "point": ui["point"]}, ensure_ascii=False)
    foot = (f'<a href="{home_url(lang)}">SortUp</a><a href="{docs_url(lang)}">{esc(ui["docs"])}</a>'
            f'<a href="{"" if lang == "de" else "/" + lang}/impressum.html">{esc(ui["imprint"])}</a>'
            f'<a href="{"" if lang == "de" else "/" + lang}/datenschutz.html">{esc(ui["privacy"])}</a>'
            f'<a href="{"" if lang == "de" else "/" + lang}/agb.html">{esc(ui["terms"])}</a>'
            f'<a href="mailto:support@sortup.ch">support@sortup.ch</a><span class="disc">{esc(ui["disclaimer"])}</span>')
    return f"""<!DOCTYPE html>
<html lang="{HTML_LANG[lang]}" data-lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{head}
{ld({"@context": "https://schema.org", "@graph": graph})}
<link rel="stylesheet" href="/assets/kit.css">
<link rel="stylesheet" href="/assets/docs.css">
<script src="/lang-switch.js" defer></script>
</head>
<body>
<a class="skip" href="#main">{esc(ui["skip"])}</a>
<div class="sky" aria-hidden="true"></div>
<div class="progress" aria-hidden="true"></div>
<header class="dnav"><div class="in">
  <button class="menu-btn" type="button" aria-expanded="false" aria-controls="side"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h10"/></svg>{esc(ui["menu"])}</button>
  <a class="brand" href="{docs_url(lang)}"><span data-hortli="idle" data-nocard></span><span>Sort<b>Up</b></span><em>{esc(ui["docs"])}</em></a>
  <span class="sp"></span>
  <a class="home" href="{home_url(lang)}">← {esc(ui["home"])}</a>
  {sw}
</div></header>
<div class="layout">
<nav class="side" id="side" aria-label="{esc(ui["docs"])}">
  <div class="search" role="search"><i class="su" data-su="lupe"></i><input id="q" type="search" autocomplete="off" placeholder="{esc(ui["search"])}" aria-label="{esc(ui["search"])}" data-index="/assets/search-{lang}.json"><div class="results" id="results" role="listbox"></div></div>
  <h6>{esc(ui["chapters"])}</h6>
  <ol>{"".join(nav_items)}</ol>
  <div class="help"><span data-hortli="wink" data-nocard></span><span>{ui["helpbox"]}</span></div>
</nav>
<main id="main"><article>
{art}
</article></main>
{toc_html}
</div>
<footer class="dfoot"><div class="in">{foot}</div></footer>
<script src="/assets/besuch.js"></script>
<script>window.DOCS_UI = {ui_js};</script>
<script src="/assets/kit.js"></script>
<script src="/assets/docs.js"></script>
</body>
</html>
"""


def build_docs():
    ui_all = json.loads((DOCS_DIR / "ui.json").read_text(encoding="utf-8"))
    # Hortli-Stimmung pro Abschnitt (rechts im Inhaltsverzeichnis): einmal in der deutschen Quelle festgelegt
    # (`moods:` im Kopf, eine pro ##-Abschnitt), gilt für alle Sprachen, weil die Kapitel gleich aufgebaut sind.
    moods = {}
    for chap in ["index"] + CHAPTERS:
        m, _ = front((DOCS_DIR / "de" / f"{chap}.md").read_text(encoding="utf-8"))
        moods[chap] = [x.strip() for x in m.get("moods", "").split(",") if x.strip()]
    pages = []
    for lang in LANGS:
        ui = ui_all[lang]
        chapters, rendered = [], {}
        for chap in ["index"] + CHAPTERS:
            src = DOCS_DIR / lang / f"{chap}.md"
            if not src.exists():
                print(f"  fehlt: {src.relative_to(ROOT)}")
                continue
            meta, body, toc = render_doc(src.read_text(encoding="utf-8"), lang, ui)
            chapters.append((chap, meta))
            rendered[chap] = (meta, body, toc)
        tocs = {c: t for c, (_, _, t) in rendered.items()}
        rendered = {c: (m, link_doc(b, lang, c, tocs, ui), t) for c, (m, b, t) in rendered.items()}
        index = []
        for chap, (meta, body, toc) in rendered.items():
            out = ROOT / docs_url(lang, chap).strip("/") / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(docs_page(lang, chap, meta, body, toc, chapters, ui, moods.get(chap, ())), encoding="utf-8")
            pages.append(docs_url(lang, chap))
            # Suchindex: ein Eintrag pro Abschnitt
            parts = re.split(r'(<h2 id="[^"]+">.*?</h2>)', body)
            index.append({"u": docs_url(lang, chap), "t": meta["title"], "h": "", "x": plain(parts[0])[:600]})
            for k in range(1, len(parts), 2):
                hid = re.search(r'id="([^"]+)"', parts[k]).group(1)
                index.append({"u": docs_url(lang, chap) + "#" + hid, "t": meta["nav"], "h": plain(parts[k]).lstrip("# "),
                              "x": plain(parts[k + 1] if k + 1 < len(parts) else "")[:600]})
        (ROOT / "assets" / f"search-{lang}.json").write_text(json.dumps(index, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    return pages


def build_404():
    ui = json.loads((DOCS_DIR / "ui.json").read_text(encoding="utf-8"))
    rows = "".join(f'<section lang="{l}" data-l="{l}"{" hidden" if l != "de" else ""}><h1>{esc(ui[l]["lost_t"])}</h1><p>{esc(ui[l]["lost_p"])}</p>'
                   f'<div class="row"><a class="chunky" href="{home_url(l)}">{esc(ui[l]["home"])}</a><a class="chunky dark" href="{docs_url(l)}">{esc(ui[l]["docs"])}</a></div></section>'
                   for l in LANGS)
    (ROOT / "404.html").write_text(f"""<!DOCTYPE html>
<html lang="de-CH" data-lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>404 – SortUp</title>
<meta name="robots" content="noindex">
{icons()}
<link rel="stylesheet" href="/assets/kit.css">
<link rel="stylesheet" href="/assets/docs.css">
</head>
<body>
<div class="sky" aria-hidden="true"></div>
<main class="lost"><span data-hortli="sad" data-nocard data-jump></span>{rows}</main>
<script src="/assets/kit.js"></script>
<script>
(function () {{
  var m = location.pathname.match(/^\\/(en|fr|it)\\//), l = m ? m[1] : '';
  if (!l) {{ try {{ l = localStorage.getItem('sortup.lang') || ''; }} catch (_) {{}} }}
  if (!/^(en|fr|it)$/.test(l)) l = 'de';
  document.querySelectorAll('[data-l]').forEach(function (s) {{ s.hidden = s.dataset.l !== l; }});
  document.documentElement.lang = l;
  document.querySelectorAll('[data-hortli]').forEach(mountHortli);
}})();
</script>
</body>
</html>
""", encoding="utf-8")


def build_sitemap(doc_pages):
    groups = [[home_url(l) for l in LANGS]]
    for chap in ["index"] + CHAPTERS:
        groups.append([docs_url(l, chap) for l in LANGS])
    for d in ["agb", "datenschutz", "impressum"]:
        groups.append([f"/{d}.html" if l == "de" else f"/{l}/{d}.html" for l in LANGS])
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for g in groups:
        for u in g:
            prio = "1.0" if u in groups[0] else "0.8" if "/docs/" in u else "0.3"
            out.append(f"  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod><priority>{prio}</priority>")
            for l, alt in zip(LANGS, g):
                out.append(f'    <xhtml:link rel="alternate" hreflang="{HTML_LANG[l] if l != "en" else "en"}" href="{SITE}{alt}"/>')
            out.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{g[0]}"/>')
            out.append("  </url>")
    out.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(out) + "\n", encoding="utf-8")


def main():
    build_home()
    build_kit()
    pages = build_docs()
    build_404()
    build_sitemap(pages)
    print("ok")


if __name__ == "__main__":
    main()
