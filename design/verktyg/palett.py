"""Färgextraktion ur SoulBeat-bilderna: k-means i OKLab, per bild och poolat.
Skriver palett.json + palett.png (färgrutor per bild)."""
import sys, glob, os, json
import numpy as np
from PIL import Image, ImageDraw

def srgb_to_lin(c):
    c = c / 255.0
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)

def lin_to_srgb(c):
    c = np.clip(c, 0, 1)
    return np.where(c <= 0.0031308, 12.92 * c, 1.055 * c ** (1 / 2.4) - 0.055) * 255

M1 = np.array([[0.4122214708, 0.5363325363, 0.0514459929],
               [0.2119034982, 0.6806995451, 0.1073969566],
               [0.0883024619, 0.2817188376, 0.6299787005]])
M2 = np.array([[0.2104542553, 0.7936177850, -0.0040720468],
               [1.9779984951, -2.4285922050, 0.4505937099],
               [0.0259040371, 0.7827717662, -0.8086757660]])

def rgb_to_oklab(rgb):
    lin = srgb_to_lin(rgb)
    lms = lin @ M1.T
    return np.cbrt(lms) @ M2.T

def oklab_to_rgb(lab):
    lms_ = lab @ np.linalg.inv(M2).T
    lin = (lms_ ** 3) @ np.linalg.inv(M1).T
    return lin_to_srgb(lin)

def kmeans(X, k, iters=40, seed=1):
    rng = np.random.default_rng(seed)
    # k-means++ init
    C = [X[rng.integers(len(X))]]
    for _ in range(k - 1):
        d = np.min(((X[:, None, :] - np.array(C)[None]) ** 2).sum(-1), axis=1)
        C.append(X[rng.choice(len(X), p=d / d.sum())])
    C = np.array(C)
    for _ in range(iters):
        lab = np.argmin(((X[:, None, :] - C[None]) ** 2).sum(-1), axis=1)
        C = np.array([X[lab == j].mean(0) if (lab == j).any() else C[j] for j in range(k)])
    counts = np.bincount(lab, minlength=k)
    return C, counts / counts.sum()

def lch(lab):
    L, a, b = lab
    return L, float(np.hypot(a, b)), float(np.degrees(np.arctan2(b, a)) % 360)

def hexc(rgb):
    r, g, b = [int(round(v)) for v in rgb]
    return f"#{r:02x}{g:02x}{b:02x}"

files = [f for f in sorted(glob.glob(sys.argv[1]))
         if not os.path.basename(f).startswith(("og-", "louna-ponyo-dans."))]
out = {}
pool = []
for f in files:
    im = Image.open(f).convert("RGB")
    im.thumbnail((180, 180))
    px = np.asarray(im).reshape(-1, 3).astype(float)
    lab = rgb_to_oklab(px)
    pool.append(lab)
    C, w = kmeans(lab, 6)
    order = np.argsort(-w)
    out[os.path.basename(f)] = [
        {"hex": hexc(oklab_to_rgb(C[i])), "andel": round(float(w[i]), 3),
         "oklch": [round(x, 3) for x in lch(C[i])]} for i in order]

allp = np.vstack(pool)
C, w = kmeans(allp, 14, iters=60)
order = np.argsort(-w)
out["_poolat"] = [{"hex": hexc(oklab_to_rgb(C[i])), "andel": round(float(w[i]), 3),
                   "oklch": [round(x, 3) for x in lch(C[i])]} for i in order]

# Mättade kluster (C > 0.06) poolat separat, så accentfärgerna inte drunknar i neutraler
sat = allp[np.hypot(allp[:, 1], allp[:, 2]) > 0.06]
C2, w2 = kmeans(sat, 8, iters=60)
o2 = np.argsort(-w2)
out["_mattade"] = [{"hex": hexc(oklab_to_rgb(C2[i])), "andel": round(float(w2[i]), 3),
                    "oklch": [round(x, 3) for x in lch(C2[i])]} for i in o2]

json.dump(out, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# Färgrutor
rows = list(out.items())
img = Image.new("RGB", (1100, 34 * len(rows) + 10), "white")
d = ImageDraw.Draw(img)
for r, (name, sw) in enumerate(rows):
    y = 5 + r * 34
    d.text((5, y + 10), name[:28], fill="black")
    for i, s in enumerate(sw):
        x = 220 + i * 60
        d.rectangle([x, y, x + 56, y + 30], fill=s["hex"])
img.save(sys.argv[3])
for k in ("_poolat", "_mattade"):
    print(k)
    for s in out[k]:
        print(f"  {s['hex']}  {s['andel']:.3f}  L{s['oklch'][0]:.2f} C{s['oklch'][1]:.3f} h{s['oklch'][2]:.0f}")
