"""Tonskalor i OKLCH ur bildpaletten + kontrastkontroll (WCAG 2.2 och APCA-W3 0.0.98G).
Skriver skalor.json och kontrast.md."""
import json, math
import numpy as np

M1 = np.array([[0.4122214708, 0.5363325363, 0.0514459929],
               [0.2119034982, 0.6806995451, 0.1073969566],
               [0.0883024619, 0.2817188376, 0.6299787005]])
M2 = np.array([[0.2104542553, 0.7936177850, -0.0040720468],
               [1.9779984951, -2.4285922050, 0.4505937099],
               [0.0259040371, 0.7827717662, -0.8086757660]])
iM1, iM2 = np.linalg.inv(M1), np.linalg.inv(M2)

def oklch_to_lin(L, C, h):
    a, b = C * math.cos(math.radians(h)), C * math.sin(math.radians(h))
    lms = iM2 @ np.array([L, a, b])
    return iM1 @ (lms ** 3)

def in_gamut(lin):
    return np.all(lin >= -1e-4) and np.all(lin <= 1 + 1e-4)

def to_hex(lin):
    lin = np.clip(lin, 0, 1)
    s = np.where(lin <= 0.0031308, 12.92 * lin, 1.055 * lin ** (1 / 2.4) - 0.055)
    return "#" + "".join(f"{int(round(v * 255)):02x}" for v in s)

def fit(L, C, h):
    """Sänk kroma tills färgen ryms i sRGB (behåll L och h)."""
    while C > 0 and not in_gamut(oklch_to_lin(L, C, h)):
        C -= 0.002
    return round(C, 3)

def hex_to_rgb(hx):
    return [int(hx[i:i + 2], 16) / 255 for i in (1, 3, 5)]

def wcag(a, b):
    def lum(hx):
        r = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in hex_to_rgb(hx)]
        return 0.2126 * r[0] + 0.7152 * r[1] + 0.0722 * r[2]
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)

def apca(txt, bg):
    def y(hx):
        r, g, b = hex_to_rgb(hx)
        Y = 0.2126729 * r ** 2.4 + 0.7151522 * g ** 2.4 + 0.0721750 * b ** 2.4
        return Y + (0.022 - Y) ** 1.414 if Y < 0.022 else Y
    yt, yb = y(txt), y(bg)
    if abs(yb - yt) < 0.0005:
        return 0.0
    if yb > yt:
        s = (yb ** 0.56 - yt ** 0.57) * 1.14
        return 0.0 if s < 0.1 else (s - 0.027) * 100
    s = (yb ** 0.65 - yt ** 0.62) * 1.14
    return 0.0 if s > -0.1 else (s + 0.027) * 100

STEPS = [50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950]
LS = [0.975, 0.95, 0.90, 0.84, 0.76, 0.68, 0.58, 0.48, 0.38, 0.27, 0.19]
# familj: (nyans, toppkroma, toppsteg-index, källa i bilderna)
FAM = {
    "jord":       (58, 0.035, 8, "#190f09 / #302718: jord, trumskaft, mörka skuggor (alla Louna-bilder)"),
    "terrakotta": (45, 0.165, 5, "#e17b45 / #df8a59: Lounas orange kläder (louna-dans-1/2, ponyo-eld)"),
    "mossa":      (116, 0.165, 3, "#c6d25c / #a3ac48 / #61752e: mossa och vårgrönt (louna-grounding, louna-dans-1/2)"),
    "ockra":      (72, 0.11, 3, "#e9b887 / #ddc8b1: trumskinn och trägolv (louna-shamantrumma, ponyo-ramtrummor)"),
}
scales = {}
for name, (h, cmax, peak, src) in FAM.items():
    row = []
    for i, (st, L) in enumerate(zip(STEPS, LS)):
        # kroma faller mjukt bort från toppsteget, hårdare mot ljusa toner
        dist = abs(i - peak)
        C = cmax * max(0.18, 1 - 0.16 * dist - (0.12 if i < peak and i <= 1 else 0))
        if name == "jord":
            C = cmax if i >= 6 else 0.012 + 0.004 * i
        C = fit(L, C, h)
        row.append({"steg": st, "oklch": [L, C, h], "hex": to_hex(oklch_to_lin(L, C, h))})
    scales[name] = {"kalla": src, "steg": row}

def g(fam, st):
    return next(x["hex"] for x in scales[fam]["steg"] if x["steg"] == st)

# Linne: nästan vit, svagt grön, medvetet INTE krämpapper (h 105, kroma 0.012)
linne = to_hex(oklch_to_lin(0.985, fit(0.985, 0.012, 105), 105))
scales["linne"] = {"kalla": "#f3eed8 ljusaste klustret, dragen mot grönt och nästan vitt", "steg": [
    {"steg": 0, "oklch": [0.985, 0.012, 105], "hex": linne}]}

PAIRS = [
    # (text, grund, beskrivning, krav)
    (g("jord", 950), linne, "brödtext på linne", "body"),
    (g("jord", 700), linne, "dämpad text på linne", "body"),
    (g("terrakotta", 700), linne, "länk/accenttext på linne", "body"),
    (g("jord", 950), g("terrakotta", 500), "text på solfält (terrakotta-500)", "body"),
    (g("jord", 800), g("terrakotta", 500), "dämpad text på solfält", "large"),
    (g("jord", 950), g("mossa", 300), "text på mossfält (mossa-300)", "body"),
    (g("jord", 950), g("ockra", 200), "text på trumskinn (ockra-200)", "body"),
    (linne, g("jord", 900), "linne på jordfält", "body"),
    (g("mossa", 300), g("jord", 900), "mossa-300 på jordfält (rubrik, knapp)", "body"),
    (g("terrakotta", 400), g("jord", 900), "terrakotta-400 på jordfält", "large"),
    (g("ockra", 200), g("jord", 900), "ockra-200 på jordfält (dämpad)", "body"),
    (linne, g("jord", 950), "knapptext linne på jord-950", "body"),
    (g("jord", 950), g("mossa", 300), "knapptext jord på mossa-300", "body"),
    (g("terrakotta", 800), linne, "felmeddelande på linne", "body"),
    (g("mossa", 800), linne, "bekräftelse på linne", "body"),
    (g("jord", 950), g("terrakotta", 500), "fokusring jord på solfält", "ui"),
    (g("jord", 950), linne, "fokusring jord på linne", "ui"),
    (g("mossa", 300), g("jord", 900), "fokusring mossa på jordfält", "ui"),
    (g("jord", 600), linne, "fältkant (input) jord-600 på linne", "ui"),
    (linne, g("terrakotta", 500), "VARNING: linne på solfält", "body"),
    (linne, g("terrakotta", 600), "linne på terrakotta-600", "body"),
]
KRAV = {"body": (4.5, 75), "large": (3.0, 60), "ui": (3.0, 30)}
rows = []
for t, b, d, k in PAIRS:
    w, a = wcag(t, b), apca(t, b)
    wk, ak = KRAV[k]
    ok = "ja" if (w >= wk and abs(a) >= ak) else ("bara WCAG" if w >= wk else "NEJ")
    rows.append((d, t, b, round(w, 2), round(a, 1), k, ok))

json.dump(scales, open("skalor.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
with open("kontrast.md", "w", encoding="utf-8") as f:
    f.write("| Par | Text | Grund | WCAG | APCA Lc | Krav | Klarar |\n|---|---|---|---|---|---|---|\n")
    for r in rows:
        f.write(f"| {r[0]} | `{r[1]}` | `{r[2]}` | {r[3]}:1 | {r[4]} | {r[5]} | {r[6]} |\n")
for n, s in scales.items():
    print(n, " ".join(f"{x['steg']}:{x['hex']}" for x in s["steg"]))
print(open("kontrast.md", encoding="utf-8").read())
