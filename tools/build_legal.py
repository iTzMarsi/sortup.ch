#!/usr/bin/env python3
"""Erzeugt die Rechtstexte von sortup.ch aus legal/<sprache>/<dok>.md.

    python3 tools/build_legal.py

Ausgabe:
  agb.html, datenschutz.html, impressum.html            (Deutsch, massgebend)
  en/…, fr/…, it/…                                       (Übersetzungen)
  agb/index.html, datenschutz/index.html, impressum/…    (Kurz-URLs, leiten in die passende Sprache)
  Sprach-Umschalter-CSS in index.html und redeem/index.html (zwischen den lsw-Markern)

Die Anker (#…) kommen aus der deutschen Fassung und gelten in allen Sprachen gleich, damit der
Umschalter den Abschnitt behält. Darum müssen alle Sprachen dieselben Überschriften in derselben
Reihenfolge haben (das Skript prüft das).

Benötigt: pip install markdown
"""
import html
import re
import sys
import unicodedata
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "legal"
LANGS = ["de", "en", "fr", "it"]
DOCS = ["agb", "datenschutz", "impressum"]
SITE = "https://sortup.ch"

LANG_NAMES = {"de": "Deutsch", "en": "English", "fr": "Français", "it": "Italiano"}
HTML_LANG = {"de": "de-CH", "en": "en", "fr": "fr-CH", "it": "it-CH"}

UI = {
    "de": {
        "toc": "Inhalt", "back": "SortUp", "home": "Startseite",
        "agb": "AGB", "datenschutz": "Datenschutz", "impressum": "Impressum",
        "switch": "Sprache wählen",
        "title": {"agb": "Nutzungsbedingungen", "datenschutz": "Datenschutzerklärung", "impressum": "Impressum"},
        "desc": {"agb": "Nutzungsbedingungen (AGB) der App SortUp.",
                 "datenschutz": "Datenschutzerklärung der App SortUp und der Website sortup.ch.",
                 "impressum": "Impressum von SortUp."},
        "note": None,
    },
    "en": {
        "toc": "Contents", "back": "SortUp", "home": "Home",
        "agb": "Terms", "datenschutz": "Privacy", "impressum": "Legal notice",
        "switch": "Choose language",
        "title": {"agb": "Terms of Use", "datenschutz": "Privacy Policy", "impressum": "Legal Notice"},
        "desc": {"agb": "Terms of use of the SortUp app.",
                 "datenschutz": "Privacy policy of the SortUp app and the sortup.ch website.",
                 "impressum": "Legal notice of SortUp."},
        "note": "This is a translation for your convenience. Only the <a href=\"{de}\" hreflang=\"de\">German version</a> is legally binding.",
    },
    "fr": {
        "toc": "Sommaire", "back": "SortUp", "home": "Accueil",
        "agb": "CG", "datenschutz": "Confidentialité", "impressum": "Mentions légales",
        "switch": "Choisir la langue",
        "title": {"agb": "Conditions d’utilisation", "datenschutz": "Politique de confidentialité", "impressum": "Mentions légales"},
        "desc": {"agb": "Conditions d’utilisation de l’app SortUp.",
                 "datenschutz": "Politique de confidentialité de l’app SortUp et du site sortup.ch.",
                 "impressum": "Mentions légales de SortUp."},
        "note": "Ceci est une traduction fournie à titre informatif. Seule la <a href=\"{de}\" hreflang=\"de\">version allemande</a> fait foi.",
    },
    "it": {
        "toc": "Indice", "back": "SortUp", "home": "Home",
        "agb": "CG", "datenschutz": "Privacy", "impressum": "Note legali",
        "switch": "Scegli la lingua",
        "title": {"agb": "Condizioni d’uso", "datenschutz": "Informativa sulla privacy", "impressum": "Note legali"},
        "desc": {"agb": "Condizioni d’uso dell’app SortUp.",
                 "datenschutz": "Informativa sulla privacy dell’app SortUp e del sito sortup.ch.",
                 "impressum": "Note legali di SortUp."},
        "note": "Questa è una traduzione a titolo informativo. Fa fede unicamente la <a href=\"{de}\" hreflang=\"de\">versione tedesca</a>.",
    },
}

GLOBE = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>'
CHEV = '<svg class="lsw-chev" viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>'
CHECK = '<svg class="lsw-check" viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'


def switcher(cur, hrefs, label, keep_hash=False, extra_attr=""):
    """Markup des Umschalters. hrefs: {lang: url}."""
    items = []
    for l in LANGS:
        kh = " data-keep-hash" if keep_hash else ""
        items.append(
            f'<li><a href="{hrefs[l]}" data-lang="{l}" hreflang="{l}" lang="{l}"{kh} '
            f'aria-current="{"true" if l == cur else "false"}">'
            f'<span class="lsw-code">{l.upper()}</span>{LANG_NAMES[l]}{CHECK}</a></li>'
        )
    return (
        f'<div class="lsw"{extra_attr}><button class="lsw-btn" type="button" aria-haspopup="true" aria-expanded="false" '
        f'aria-label="{html.escape(label)}: {LANG_NAMES[cur]}">{GLOBE}<span class="lsw-cur">{cur.upper()}</span>{CHEV}</button>'
        f'<ul class="lsw-menu" aria-label="{html.escape(label)}">{"".join(items)}</ul></div>'
    )


def slug(s):
    s = s.lower().replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    s = re.sub(r"^\d+\.\s*", "", s)
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def render(md_text, lang="de"):
    if lang == "fr":  # französische Typografie: geschützte Leerschläge vor : ; ! ? » und nach «
        md_text = re.sub(r" ([:;!?»])", "\u00a0\\1", md_text).replace("« ", "«\u00a0")
    # <a@b> → normaler mailto-Link (Python-Markdown würde die Adresse sonst verschleiern)
    md_text = re.sub(r"<([\w.+-]+@[\w.-]+)>", r"[\1](mailto:\1)", md_text)
    body = markdown.markdown(md_text, extensions=["tables", "attr_list", "sane_lists"], output_format="html")
    body = body.replace("<table>", '<div class="tbl"><table>').replace("</table>", "</table></div>")
    m = re.match(r"\s*<h1>(.*?)</h1>\s*", body, re.S)
    if not m:
        sys.exit("Erste Zeile muss '# Titel' sein")
    return m.group(1), body[m.end():]


HEAD_RE = re.compile(r'<(h[23])(?: id="([^"]*)")?>(.*?)</\1>', re.S)


def heading_ids(body):
    out = []
    for tag, hid, text in HEAD_RE.findall(body):
        out.append((tag, hid or slug(re.sub("<[^>]+>", "", html.unescape(text)))))
    return out


def apply_ids(body, ids, where):
    found = HEAD_RE.findall(body)
    if [t for t, _, _ in found] != [t for t, _ in ids]:
        sys.exit(f"{where}: Überschriften passen nicht zur deutschen Fassung "
                 f"({len(found)} statt {len(ids)} bzw. andere Ebenen)")
    it = iter(ids)

    def rep(m):
        tag, hid = next(it)
        return f'<{tag} id="{hid}">{m.group(3)}</{tag}>'
    return HEAD_RE.sub(rep, body)


def page(lang, doc, title, body, ids, stand):
    ui = UI[lang]
    pre = "" if lang == "de" else "../"
    def url(l, d):  # relativ zur aktuellen Seite
        if l == lang:
            return f"{d}.html"
        if lang == "de":
            return f"{l}/{d}.html"
        return f"../{d}.html" if l == "de" else f"../{l}/{d}.html"

    def abs_url(l, d):
        return f"{SITE}/{d}.html" if l == "de" else f"{SITE}/{l}/{d}.html"

    home = "/" if lang == "de" else f"/{lang}/"  # Startseite gibt es pro Sprache (tools/build_site.py)
    toc = ""
    h2 = [(hid, txt) for (tag, hid), (_, _, txt) in zip(ids, HEAD_RE.findall(body)) if tag == "h2"]
    if len(h2) > 2:
        lis = "".join(f'<li><a href="#{hid}">{re.sub(r"^\d+\.\s*", "", txt)}</a></li>' for hid, txt in h2)
        toc = f'<nav class="toc" aria-label="{ui["toc"]}"><b>{ui["toc"]}</b><ol>{lis}</ol></nav>\n'
    note = ""
    if ui["note"]:
        note = f'<p class="tr-note">{ui["note"].format(de=url("de", doc) + "")}</p>\n'
    alts = "\n".join(f'<link rel="alternate" hreflang="{HTML_LANG[l] if l != "en" else "en"}" href="{abs_url(l, doc)}">' for l in LANGS)
    alts += f'\n<link rel="alternate" hreflang="x-default" href="{abs_url("de", doc)}">'
    sw = switcher(lang, {l: url(l, doc) for l in LANGS}, ui["switch"], keep_hash=True)
    foot = " · ".join([f'<a href="{home}">{ui["home"]}</a>'] + [f'<a href="{url(lang, d)}">{ui[d]}</a>' for d in DOCS] +
                      ['<a href="mailto:support@sortup.ch">support@sortup.ch</a>'])
    return f"""<!DOCTYPE html>
<html lang="{HTML_LANG[lang]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(ui["title"][doc])} – SortUp</title>
<meta name="description" content="{html.escape(ui["desc"][doc])}">
<link rel="canonical" href="{abs_url(lang, doc)}">
{alts}
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<style>
@font-face{{font-family:Nunito;src:url({pre}fonts/Nunito-Regular.woff2) format("woff2");font-weight:400;font-display:swap}}
@font-face{{font-family:Nunito;src:url({pre}fonts/Nunito-Bold.woff2) format("woff2");font-weight:700;font-display:swap}}
@font-face{{font-family:Nunito;src:url({pre}fonts/Nunito-Black.woff2) format("woff2");font-weight:900;font-display:swap}}
*{{box-sizing:border-box}}
body{{font-family:Nunito,system-ui,sans-serif;background:#0F1020;color:#F4F2FF;line-height:1.6;margin:0}}
main{{max-width:760px;margin:0 auto;padding:20px 22px 80px}}
.top{{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:24px;position:sticky;top:0;z-index:5;padding:12px 0;background:rgba(15,16,32,.86);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px)}}
.top>a{{color:#F4F2FF;text-decoration:none;font-weight:900;display:inline-flex;align-items:center;gap:6px;min-height:40px}}
.top>a:hover{{color:#A78BFA}}
h1{{font-weight:900;font-size:clamp(1.55em,7.5vw,2.2em);line-height:1.1;hyphens:auto;-webkit-hyphens:auto;overflow-wrap:break-word;margin:.2em 0 .5em}} h2{{font-weight:900;color:#A78BFA;margin-top:1.8em;scroll-margin-top:76px}}
h3{{font-weight:900;margin-top:1.4em;scroll-margin-top:76px}}
a{{color:#A78BFA;overflow-wrap:anywhere;font-weight:700;text-decoration:underline;text-decoration-color:rgba(167,139,250,.4);text-decoration-thickness:1.5px;text-underline-offset:3px;transition:color .15s,text-decoration-color .15s}}
a:hover{{color:#DDD6FE;text-decoration-color:#A78BFA}} nav.toc a{{text-decoration-style:dotted}} b,strong{{font-weight:700}}
.tbl{{overflow-x:auto}} table{{border-collapse:collapse;width:100%}} td,th{{border:1px solid #363A6B;padding:8px;text-align:left;vertical-align:top}}
th{{background:#1A1B33}} li{{margin:.25em 0}}
nav.toc{{background:#1A1B33;border-radius:12px;padding:12px 18px;margin:1.5em 0}} nav.toc ol{{margin:.3em 0;padding-left:1.4em}}
.tr-note{{background:#1A1B33;border-left:4px solid #FBBF24;padding:10px 14px;border-radius:8px;color:#CCCAE8;font-size:.95em}}
.foot{{margin-top:3em;border-top:1px solid #363A6B;padding-top:1em;color:#A9A6C9;font-size:.95em}}
{LSW_CSS}</style>
<script src="{pre}lang-switch.js" defer></script>
</head>
<body><main>
<div class="top"><a href="{home}">← {ui["back"]}</a>{sw}</div>
<h1>{title}</h1>
{stand}{note}{toc}{body.strip()}
<p class="foot">{foot}</p>
</main></body></html>
"""


def stub(doc):
    """Kurz-URL /agb/ usw.: Sprache aus ?lang, gespeicherter Wahl oder Browser, sonst Deutsch."""
    t = UI["de"]["title"][doc]
    return f"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<title>{t} – SortUp</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{SITE}/{doc}.html">
<script>
(function () {{
  var L = ['en', 'fr', 'it'], l = '';
  try {{ l = (new URLSearchParams(location.search).get('lang') || '').toLowerCase(); }} catch (_) {{}}
  if (l !== 'de' && L.indexOf(l) < 0) {{ try {{ l = localStorage.getItem('sortup.lang') || ''; }} catch (_) {{}} }}
  if (l !== 'de' && L.indexOf(l) < 0) {{
    var n = (navigator.languages && navigator.languages[0]) || navigator.language || 'de';
    l = n.slice(0, 2).toLowerCase();
  }}
  location.replace((L.indexOf(l) >= 0 ? '/' + l : '') + '/{doc}.html' + location.hash);
}})();
</script>
<noscript><meta http-equiv="refresh" content="0; url=/{doc}.html"></noscript>
</head>
<body><p><a href="/{doc}.html">{t}</a> · <a href="/en/{doc}.html">EN</a> · <a href="/fr/{doc}.html">FR</a> · <a href="/it/{doc}.html">IT</a></p></body>
</html>
"""


def inject_css(path):
    p = ROOT / path
    s = p.read_text(encoding="utf-8")
    new, n = re.subn(r"/\* lsw:start \*/.*?/\* lsw:end \*/", lambda _: f"/* lsw:start */\n{LSW_CSS}/* lsw:end */", s, flags=re.S)
    if n != 1:
        sys.exit(f"{path}: lsw-Marker nicht gefunden")
    if new != s:
        p.write_text(new, encoding="utf-8")


LSW_CSS = (ROOT / "tools" / "lang-switch.css").read_text(encoding="utf-8")


def main():
    for doc in DOCS:
        ids = None
        for lang in LANGS:
            src = SRC / lang / f"{doc}.md"
            title, body = render(src.read_text(encoding="utf-8"), lang)
            if lang == "de":
                ids = heading_ids(body)
                seen = set()
                for _, i in ids:
                    if i in seen:
                        sys.exit(f"{src}: Anker doppelt: {i}")
                    seen.add(i)
            body = apply_ids(body, ids, src)
            # «Stand: …»-Absatz bleibt vor dem Inhaltsverzeichnis
            stand = ""
            m = re.match(r"\s*(<p>[^<]*\d{4}\.?</p>)\s*", body)
            if m:
                stand, body = m.group(1) + "\n", body[m.end():]
            out = ROOT / (f"{doc}.html" if lang == "de" else f"{lang}/{doc}.html")
            out.parent.mkdir(exist_ok=True)
            out.write_text(page(lang, doc, title, body, ids, stand), encoding="utf-8")
        (ROOT / doc).mkdir(exist_ok=True)
        (ROOT / doc / "index.html").write_text(stub(doc), encoding="utf-8")
    for p in ["index.html", "redeem/index.html"]:
        inject_css(p)
    print("ok")


if __name__ == "__main__":
    main()
