"""En källa för alla SoulBeat-tokens. Skriver:
  ds/project/tokens.json      (Design System-artefaktens listformat)
  ds/project/tokens.css       (första genererade tokens.css)
  repo/design/tokens.json     (W3C Design Tokens, DTCG)
  repo/design/soulbeat-tokens.css (samma CSS för sajten)
  kontrast-teman.md           (WCAG 2.2 + APCA per tema)
"""
import json, os, sys, importlib.util, io, contextlib
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = sys.argv[1]
spec = importlib.util.spec_from_file_location("s", os.path.join(HERE, "skalor.py"))
s = importlib.util.module_from_spec(spec)
cwd = os.getcwd(); os.chdir(HERE)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(s)
os.chdir(cwd)
SC = s.scales

def H(fam, st):
    return next(x["hex"] for x in SC[fam]["steg"] if x["steg"] == st)
def OK(fam, st):
    L, C, h = next(x["oklch"] for x in SC[fam]["steg"] if x["steg"] == st)
    return f"oklch({L:.3f} {C:.3f} {h})"

LINNE = SC["linne"]["steg"][0]["hex"]

# ---------- Råskalor ----------
raw = []
for fam in ("terrakotta", "mossa", "ockra", "jord"):
    for x in SC[fam]["steg"]:
        raw.append((f"{fam}-{x['steg']}", x["hex"], OK(fam, x["steg"]), f"Råskala {fam}, steg {x['steg']}. Källa: {SC[fam]['kalla']}."))
raw.append(("linne", LINNE, "oklch(0.985 0.012 105)", "Ljusaste grunden: nästan vit, svagt grön. Medvetet inte krämpapper."))

# ---------- Semantiska tokens: (namn, ljus, mörk, användning) ----------
# Fälten (sol, mossa, trumskinn) är samma i båda teman: de är identiteten.
SEM = [
    ("grund", "linne", "jord-900", "Sidans grund. Löptext, FAQ, formulär. Ljust: linne. Mörkt: jord-900 (brunt, aldrig svart)."),
    ("grund-falt", "linne", "jord-950", "Bakgrund i inmatningsfält."),
    ("text", "jord-950", "linne", "Brödtext och rubriker på grund och grund-falt."),
    ("text-dampad", "jord-700", "ockra-200", "Sekundär text på grund: bildtexter, metadata. Aldrig på solfält."),
    ("text-lank", "terrakotta-700", "terrakotta-200", "Länkar i löptext på grund. Alltid understrukna."),
    ("falt-sol", "terrakotta-500", "terrakotta-500", "Solfältet: hero och premiärblock. Bara stor text (24 px fet eller större) på det, se README."),
    ("text-pa-sol", "jord-950", "jord-950", "All text och alla streck på falt-sol, i båda teman."),
    ("falt-mossa", "mossa-300", "mossa-300", "Mossfältet: sektionsband, nyhetsbrev. Brödtext tillåten."),
    ("text-pa-mossa", "jord-950", "jord-950", "Text på falt-mossa."),
    ("falt-trumskinn", "ockra-200", "ockra-200", "Trumskinnsfältet: citat, lugna partier (meditation, lounge)."),
    ("text-pa-trumskinn", "jord-950", "jord-950", "Text på falt-trumskinn."),
    ("falt-jord", "jord-900", "jord-950", "Jordfältet: sidfot och kalendersektion. Ett per sida, högst två."),
    ("text-pa-jord", "linne", "linne", "Brödtext på falt-jord."),
    ("accent-pa-jord", "mossa-300", "mossa-300", "Rubriker och knappar på falt-jord. 16 px halvfet eller större."),
    ("knapp", "jord-950", "mossa-300", "Fyllning på huvudknappen på grund."),
    ("text-pa-knapp", "linne", "jord-950", "Text på knapp."),
    ("kant", "jord-950", "linne", "Knappkanter (2 px), avdelare som bär betydelse."),
    ("kant-falt", "jord-600", "jord-400", "Ram runt inmatningsfält (2 px)."),
    ("fokus", "jord-950", "mossa-300", "Fokusring, 3 px heldragen med 3 px avstånd. På falt-jord byts den till accent-pa-jord."),
    ("fel", "terrakotta-800", "terrakotta-200", "Felmeddelande i formulär, alltid med ord, aldrig bara färg."),
    ("bekraftelse", "mossa-800", "mossa-200", "Bekräftelse efter skickat formulär, alltid med ord."),
]

TEXT_PAIRS = [  # (text-token, grund-token, krav)
    ("text", "grund", "body"), ("text-dampad", "grund", "body"), ("text-lank", "grund", "body"),
    ("text", "grund-falt", "body"), ("text-pa-sol", "falt-sol", "large"), ("text-pa-mossa", "falt-mossa", "body"),
    ("text-pa-trumskinn", "falt-trumskinn", "body"), ("text-pa-jord", "falt-jord", "body"),
    ("accent-pa-jord", "falt-jord", "bold16"), ("text-pa-knapp", "knapp", "bold16"),
    ("fel", "grund", "body"), ("bekraftelse", "grund", "body"),
    ("kant-falt", "grund", "ui"), ("kant-falt", "grund-falt", "ui"), ("fokus", "grund", "ui"),
]
KRAV = {"body": (4.5, 75, "brödtext 18 px"), "large": (3.0, 45, "24 px fet / 36 px+"),
        "bold16": (4.5, 60, "16 px halvfet+"), "ui": (3.0, 30, "kant/fokus")}

def resolve(ref):
    if ref == "linne":
        return LINNE
    fam, st = ref.rsplit("-", 1)
    return H(fam, int(st))

# ---------- Typografi ----------
FONTS = [
    {"family": "Anybody", "file": "fonts/anybody-soulbeat.woff2", "weight": "600 900", "style": "normal", "usage": "Anybody, variabel: vikt 600–900 och bredd 50–150 %. @font-face måste ange font-stretch: 50% 150%."},
    {"family": "Familjen Grotesk", "file": "fonts/familjen-grotesk-soulbeat.woff2", "weight": "400 700", "style": "normal"},
]
FAMILIES = {
    "visning": "\"Anybody\", \"Arial Narrow\", \"Roboto Condensed\", sans-serif",
    "text": "\"Familjen Grotesk\", \"Segoe UI\", \"Helvetica Neue\", Arial, sans-serif",
}
# Modulär skala: ren kvart (4:3), bas 18 px. 18 · 24 · 32 · 42.67 · 56.89 · 75.85 · 101.13 · 134.84 · 179.79
STEG = {k: round(18 * (4 / 3) ** k, 2) for k in range(-1, 9)}
TYPE_GROUPS = [
    {"name": "Visning", "family": "visning", "styles": [
        {"name": "ordbild", "fontSize": "179.79px", "lineHeight": 0.84, "fontWeight": 900, "letterSpacing": "-0.01em",
         "sample": "SoulBeat", "usage": "Bara namnet i hero. font-stretch 62 %. Mobil: 75.85 px (steg 5). Ett ord, en färg."},
        {"name": "rubrik-1", "fontSize": "56.89px", "lineHeight": 0.95, "fontWeight": 850,
         "sample": "Från landning till lounge", "usage": "Sektionsrubrik (h2). font-stretch 75 %. Mobil: 42.67 px (steg 3)."},
        {"name": "rubrik-2", "fontSize": "32px", "lineHeight": 1.0, "fontWeight": 800,
         "sample": "Öppningscirkel", "usage": "Underrubrik (h3). font-stretch 85 %. Mobil: 24 px (steg 1)."},
        {"name": "siffra", "fontSize": "42.67px", "lineHeight": 1.0, "fontWeight": 800,
         "sample": "27.11 · 08–12", "usage": "Datum och klockslag. font-stretch 110 %, tabular-nums. Mobil: 32 px."},
        {"name": "etikett", "fontSize": "18px", "lineHeight": 1.2, "fontWeight": 700,
         "sample": "Fri dans · levande musik · meditation", "usage": "Bred etikett, font-stretch 140 %. Gemener, ingen spärrning. Högst en per vy."},
    ]},
    {"name": "Text", "family": "text", "styles": [
        {"name": "ingress", "fontSize": "24px", "lineHeight": 1.4, "fontWeight": 500,
         "sample": "En morgon med fri dans, levande musik och meditation.", "usage": "Första stycket i en sektion. Högst 30 ord."},
        {"name": "brodtext", "fontSize": "18px", "lineHeight": 1.6, "fontWeight": 400,
         "sample": "Kom och gå som du vill. Upplägget formas efter månadens tema.", "usage": "All löptext. Max 62 tecken per rad."},
        {"name": "knapptext", "fontSize": "18px", "lineHeight": 1.2, "fontWeight": 600,
         "sample": "Lägg till i Google Kalender", "usage": "Knappar och fält-etiketter. Meningsversaler."},
        {"name": "liten", "fontSize": "14px", "lineHeight": 1.45, "fontWeight": 500,
         "sample": "Ungdomens hus, Malmö", "usage": "Bildtexter, juridik, formulärhjälp. Aldrig under 14 px."},
    ]},
]

SPACING = [("rum-1", "4px", "Ikon mot text."), ("rum-2", "8px", "Mellan etikett och fält."),
           ("rum-3", "12px", "Mellan knappar i en rad."), ("rum-4", "16px", "Sidmarginal på mobil, minsta."),
           ("rum-5", "24px", "Sidmarginal 375–767 px; luft i knappar."), ("rum-6", "32px", "Mellan stycken och block i en sektion."),
           ("rum-7", "48px", "Sidmarginal desktop; mellan rubrik och innehåll."), ("rum-8", "72px", "Sektionsluft mobil."),
           ("rum-9", "120px", "Sektionsluft desktop.")]
RADIUS = [("radie-0", "0", "Allt: fält, knappar, bilder, formulär. SoulBeat är fyrkantigt."),
          ("radie-1", "2px", "Bara inmatningsfält, så att de läses som fält i iOS."),
          ("radie-rund", "9999px", "Bara takten (fyra slagcirklar) och solen i loggan.")]
BORDER = [("kant-2", "2px", "Knappar, inmatningsfält."), ("kant-3", "3px", "Fokusring, takten."),
          ("horisont", "6px", "Horisontlinjen under hero, samma tjocklek som loggans horisont i 48 px.")]
BILD = [("bild-max-skarp", "1400px", "Bara alexis-dans.webp. Fullbredd tillåten."),
        ("bild-max-god", "960px", "louna-shamantrumma.webp."),
        ("bild-max-mjuk", "560px", "Mjuka bilder: alexis-gitarr, alexis-piippo, louna-trad-meditation, louna-ponyo-eld, louna-dans-1/2, louna-ponyo-dans-glad, louna-grounding, soulbeat-altare."),
        ("bild-max-mjukast", "320px", "Mjukast: louna-kora, louna-handpan, louna-gong-*, louna-ponyo-ramtrummor. Alltid i tryck.")]
LAYOUT = [("matt-text", "62ch", "Max radlängd för brodtext."), ("matt-sida", "1240px", "Max innehållsbredd.")]

# ---------- 1. Artefaktens listformat ----------
color_tokens = []
for n, hx, okl, u in raw:
    color_tokens.append({"name": n, "value": okl, "usage": u + f" ({hx})"})
for n, l, d, u in SEM:
    color_tokens.append({"name": n, "value": {"dag": "{" + l + "}", "kvall": "{" + d + "}"}, "usage": u})

ds_tokens = {
    "name": "SoulBeat", "version": 1,
    "meta": {"source": "Bilderna i soulbeat-site/bilder (k-means i OKLab), 2026-10-15"},
    "color": {"themes": [{"id": "dag", "name": "Dag (ljust)"}, {"id": "kvall", "name": "Kväll (mörkt)"}], "tokens": color_tokens},
    "type": {"fonts": FONTS, "families": FAMILIES, "groups": TYPE_GROUPS},
    "spacing": {"tokens": [{"name": n, "value": v, "usage": u} for n, v, u in SPACING]},
    "radius": {"tokens": [{"name": n, "value": v, "usage": u} for n, v, u in RADIUS]},
    "borderWidth": {"tokens": [{"name": n, "value": v, "usage": u} for n, v, u in BORDER]},
    "imageSize": {"tokens": [{"name": n, "value": v, "usage": u} for n, v, u in BILD]},
    "layout": {"tokens": [{"name": n, "value": v, "usage": u} for n, v, u in LAYOUT]},
}

# ---------- 2. CSS ----------
def css_vars():
    out = ["/* SoulBeat — generated from tokens.json */", ":root, [data-theme=\"dag\"] {"]
    for n, hx, okl, u in raw:
        out.append(f"  --{n}: {hx};")
    for n, l, d, u in SEM:
        out.append(f"  --{n}: var(--{l});")
    out.append("}")
    out.append("[data-theme=\"kvall\"] {")
    for n, l, d, u in SEM:
        if l != d:
            out.append(f"  --{n}: var(--{d});")
    out.append("}")
    out.append(":root {")
    for grp in (SPACING, RADIUS, BORDER, BILD, LAYOUT):
        for n, v, u in grp:
            out.append(f"  --{n}: {v};")
    for k, v in FAMILIES.items():
        out.append(f"  --font-{k}: {v};")
    out.append("}")
    stretch = {"ordbild": "62%", "rubrik-1": "75%", "rubrik-2": "85%", "siffra": "110%", "etikett": "140%"}
    for g in TYPE_GROUPS:
        for st in g["styles"]:
            ex = f" font-stretch: {stretch[st['name']]};" if st["name"] in stretch else ""
            ls = f" letter-spacing: {st['letterSpacing']};" if "letterSpacing" in st else ""
            out.append(f".{st['name']} {{ font-family: var(--font-{g['family']}); font-size: {st['fontSize']}; line-height: {st['lineHeight']}; font-weight: {st['fontWeight']};{ex}{ls} }}")
    for f in FONTS:
        stretch_d = " font-stretch: 50% 150%;" if f["family"] == "Anybody" else ""
        out.append(f"@font-face {{ font-family: \"{f['family']}\"; src: url(\"{f['file']}\") format(\"woff2\"); font-weight: {f['weight']};{stretch_d} font-style: normal; font-display: swap; }}")
    return "\n".join(out) + "\n"

# ---------- 3. W3C DTCG ----------
def dtcg():
    def col(hx):
        r, g, b = [int(hx[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        return {"colorSpace": "srgb", "components": [round(r, 4), round(g, 4), round(b, 4)], "hex": hx}
    t = {"$description": "SoulBeat designtokens, W3C Design Tokens (DTCG 2025.10). Källa: tokens_gen.py, en källa för alla format.",
         "farg": {"$type": "color"}, "tema": {}, "typsnitt": {}, "typografi": {}, "rum": {"$type": "dimension"},
         "radie": {"$type": "dimension"}, "kant": {"$type": "dimension"}, "bild": {"$type": "dimension"}}
    for n, hx, okl, u in raw:
        if n == "linne":
            t["farg"]["linne"] = {"$value": col(hx), "$description": u + " " + okl}
            continue
        fam, st = n.rsplit("-", 1)
        t["farg"].setdefault(fam, {})[st] = {"$value": col(hx), "$description": okl}
    def ref(r):
        return "{farg.linne}" if r == "linne" else "{farg." + r.replace("-", ".", 1) + "}" if r.count("-") == 1 else "{farg." + ".".join(r.rsplit("-", 1)) + "}"
    for theme_id, idx in (("dag", 1), ("kvall", 2)):
        t["tema"][theme_id] = {"$type": "color"}
        for row in SEM:
            t["tema"][theme_id][row[0]] = {"$value": ref(row[idx]), "$description": row[3]}
    t["typsnitt"]["visning"] = {"$type": "fontFamily", "$value": ["Anybody", "Arial Narrow", "Roboto Condensed", "sans-serif"]}
    t["typsnitt"]["text"] = {"$type": "fontFamily", "$value": ["Familjen Grotesk", "Segoe UI", "Helvetica Neue", "Arial", "sans-serif"]}
    for g in TYPE_GROUPS:
        for st in g["styles"]:
            ls = st.get("letterSpacing", "0em")
            t["typografi"][st["name"]] = {"$type": "typography", "$description": st["usage"], "$value": {
                "fontFamily": "{typsnitt." + g["family"] + "}",
                "fontSize": {"value": float(st["fontSize"].replace("px", "")), "unit": "px"},
                "fontWeight": st["fontWeight"], "lineHeight": st["lineHeight"],
                "letterSpacing": {"value": float(ls.replace("em", "")), "unit": "em"}}}
    for key, grp in (("rum", SPACING), ("radie", RADIUS), ("kant", BORDER), ("bild", BILD)):
        for n, v, u in grp:
            num = 9999 if v == "9999px" else float(v.replace("px", "") or 0)
            t[key][n] = {"$value": {"value": num, "unit": "px"}, "$description": u}
    t["skala"] = {"$type": "number", "$description": "Typskalans kvot: ren kvart 4:3, bas 18 px.",
                  "kvot": {"$value": 1.3333}, "bas": {"$value": 18}}
    return t

# ---------- 4. Kontrast per tema ----------
def contrast_md():
    semmap = {n: (l, d) for n, l, d, u in SEM}
    lines = ["| Tema | Text / märke | Grund | WCAG 2.2 | APCA Lc | Krav | Klarar |", "|---|---|---|---|---|---|---|"]
    fails = []
    for ti, tname in ((0, "dag"), (1, "kväll")):
        for tx, bg, k in TEXT_PAIRS:
            a, b = resolve(semmap[tx][ti]), resolve(semmap[bg][ti])
            w, l = s.wcag(a, b), s.apca(a, b)
            wk, lk, kd = KRAV[k]
            ok = w >= wk and abs(l) >= lk
            verdict = "ja" if ok else ("WCAG ja, APCA nej" if w >= wk else "NEJ")
            if not ok:
                fails.append((tname, tx, bg))
            lines.append(f"| {tname} | `{tx}` {a} | `{bg}` {b} | {w:.2f}:1 | {l:.1f} | {kd} | {verdict} |")
    return "\n".join(lines) + "\n", fails

ds_dir = os.path.join(HERE, "ds", "project")
os.makedirs(ds_dir, exist_ok=True)
json.dump(ds_tokens, open(os.path.join(ds_dir, "tokens.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
css = css_vars()
open(os.path.join(ds_dir, "tokens.css"), "w", encoding="utf-8", newline="\n").write(css)
os.makedirs(os.path.join(REPO, "design"), exist_ok=True)
json.dump(dtcg(), open(os.path.join(REPO, "design", "tokens.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open(os.path.join(REPO, "design", "soulbeat-tokens.css"), "w", encoding="utf-8", newline="\n").write(
    css.replace("/* SoulBeat — generated from tokens.json */", "/* SoulBeat — genererad från design/tokens.json (tokens_gen.py). Redigera inte för hand. */"))
md, fails = contrast_md()
open(os.path.join(HERE, "kontrast-teman.md"), "w", encoding="utf-8").write(md)
print(md)
print("Underkända:", fails)
print("Typskala:", STEG)
