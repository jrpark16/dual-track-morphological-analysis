# -*- coding: utf-8 -*-
"""Figure 1: flowchart of the dual-track framework (clean orthogonal layout)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "output", "figures", "Figure1.png")
os.makedirs(os.path.dirname(OUT), exist_ok=True)
plt.rcParams.update({"font.family": "Arial", "savefig.dpi": 300, "savefig.bbox": "tight"})
COL = {"A": ("#e3edf8", "#2563a8"), "B": ("#f9e6e7", "#c0394b"), "M": ("#fdf4dc", "#b8901c"),
       "L": ("#ebebf6", "#5b5b9e"), "E": ("#e4f1e7", "#2f7d5e"), "G": ("#f2f2f2", "#666666"),
       "D": ("#fff9ea", "#b7791f")}
INK, FS, LH = "#3a3a3a", 8.2, 0.2
W, H = 10.6, 16.2
fig, ax = plt.subplots(figsize=(W, H)); ax.set_xlim(0, W); ax.set_ylim(-0.35, H); ax.axis("off")
XA, XB, XC, BW = 2.5, 5.62, 8.72, 2.7
XM = (XA + XB) / 2
S = {}                                       # shape registry: name -> (cx, cy, w, h, kind)

def text(cx, cy, lines, bold_first=False, fs=FS):
    y0 = cy + (len(lines) - 1) * LH / 2
    for i, s in enumerate(lines):
        ax.text(cx, y0 - i * LH, s, ha="center", va="center", fontsize=fs, zorder=6,
                fontweight="bold" if bold_first and i == 0 else "normal")

def box(name, cx, cy, lines, c, w=BW, kind="proc", bold_first=False):
    h = len(lines) * LH + (0.3 if kind != "dec" else 0.55)
    fc, ec = COL[c]
    if kind == "proc":
        ax.add_patch(FancyBboxPatch((cx - w/2, cy - h/2), w, h, boxstyle="round,pad=0,rounding_size=0.08",
                                    fc=fc, ec=ec, lw=1.3, zorder=4))
    elif kind == "term":
        ax.add_patch(FancyBboxPatch((cx - w/2, cy - h/2), w, h, boxstyle=f"round,pad=0,rounding_size={h/2}",
                                    fc=fc, ec=ec, lw=1.3, zorder=4))
    elif kind == "data":
        k = 0.14
        ax.add_patch(Polygon([(cx - w/2 + k, cy + h/2), (cx + w/2 + k, cy + h/2), (cx + w/2 - k, cy - h/2),
                              (cx - w/2 - k, cy - h/2)], fc=fc, ec=ec, lw=1.3, zorder=4))
    elif kind == "dec":
        fc, ec = COL["D"]
        ax.add_patch(Polygon([(cx, cy + h/2), (cx + w/2, cy), (cx, cy - h/2), (cx - w/2, cy)],
                             fc=fc, ec=ec, lw=1.3, zorder=4))
    text(cx, cy, lines, bold_first)
    S[name] = (cx, cy, w, h, kind)

def P(name, side):                            # attachment point on a shape
    cx, cy, w, h, kind = S[name]
    return {"t": (cx, cy + h/2), "b": (cx, cy - h/2), "l": (cx - w/2 + (0.07 if kind == "data" else 0), cy),
            "r": (cx + w/2 - (0.07 if kind == "data" else 0), cy)}[side]

def path(pts, dashed=False, head=True, lab=None, lab_at=0, lab_off=(0.0, 0.13), rot=0):
    ls = (0, (4, 2.5)) if dashed else "-"
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=INK, lw=1.15, ls=ls, zorder=3, solid_joinstyle="miter")
    if head:
        (x0, y0), (x1, y1) = pts[-2], pts[-1]
        ax.annotate("", xy=(x1, y1), xytext=(x1 - (x1 - x0) * 1e-3, y1 - (y1 - y0) * 1e-3),
                    arrowprops=dict(arrowstyle="-|>,head_length=0.55,head_width=0.28", color=INK, lw=0, shrinkA=0, shrinkB=0),
                    zorder=5)
    if lab:
        (x0, y0), (x1, y1) = pts[lab_at], pts[lab_at + 1]
        ax.text((x0 + x1) / 2 + lab_off[0], (y0 + y1) / 2 + lab_off[1], lab, fontsize=FS - 0.8, color=INK,
                ha="center", va="center", rotation=rot, zorder=7, style="italic",
                bbox=dict(fc="white", ec="none", pad=0.6))

def stage(top, bot, title):
    ax.add_patch(FancyBboxPatch((0.12, bot), W - 0.24, top - bot, boxstyle="round,pad=0,rounding_size=0.12",
                                fc="#fbfbfb", ec="#c8c8c8", lw=0.9, zorder=1))
    ax.add_patch(FancyBboxPatch((0.12, bot), 0.62, top - bot, boxstyle="round,pad=0,rounding_size=0.12",
                                fc="#e9ecef", ec="#c8c8c8", lw=0.9, zorder=1))
    num, sub = title.split("   ", 1)
    ax.text(0.33, (top + bot) / 2, num, rotation=90, fontsize=FS + 1.4, fontweight="bold", ha="center", va="center", color="#222", zorder=2)
    ax.text(0.57, (top + bot) / 2, sub, rotation=90, fontsize=FS - 0.3, ha="center", va="center", color="#333", zorder=2)

# ---------------- Stage 1
stage(16.1, 11.35, "Stage 1   Data collection and preprocessing")
box("start", XM, 15.5, ["Start"], "G", w=1.5, kind="term")
box("dA", XA, 14.4, ["Track A: patents", "WINTELIPS query, 2020-2024", "2,638 records"], "A", kind="data", bold_first=True)
box("dB", XB, 14.4, ["Track B: comments", "4 official demo videos (YouTube", "Data API v3), 3,484 comments"], "B", kind="data", bold_first=True)
box("d1", XM, 13.05, ["Sources and collection", "window verified?"], "D", w=2.6, kind="dec")
box("fA", XA, 11.0 + 0.95 - 0.08, ["Screening: period, design rights,", "family dedup, relevance", "→ 824 valid patents"], "A")
box("fB", XB, 11.0 + 0.95 - 0.08, ["Cleaning, English only, spam", "removal → 2,775 comments;", "VADER sentiment (eq. 1)"], "B")
yb = P("start", "b")[1] - 0.22
path([P("start", "b"), (XM, yb)], head=False)
path([(XM, yb), (XA, yb), P("dA", "t")]); path([(XM, yb), (XB, yb), P("dB", "t")])
yj = P("d1", "t")[1] + 0.2
path([P("dA", "b"), (XA, yj), (XM, yj)], head=False); path([P("dB", "b"), (XB, yj), (XM, yj)], head=False)
path([(XM, yj), P("d1", "t")])
path([P("d1", "l"), (XA, P("d1", "l")[1]), P("fA", "t")], lab="yes", lab_at=0)
path([P("d1", "r"), (XB, P("d1", "r")[1]), P("fB", "t")], lab="yes", lab_at=0)
path([P("d1", "r"), (XC - 0.6, P("d1", "r")[1]), (XC - 0.6, 15.5), P("start", "r")], dashed=True,
     lab="no: re-collect / re-export", lab_at=2, lab_off=(0, 0.14))

# ---------------- Stage 2
stage(11.2, 6.55, "Stage 2   Dimension derivation (per track)")
r1, r2, r3, r4 = 10.35, 9.15, 8.0, 7.05
box("eA", XA, r1, ["Embed (MiniLM) → UMAP (5-d)", "→ K-means for each candidate K", "→ c-TF-IDF terms (eq. 2)"], "A")
box("eB", XB, r1, ["Embed (MiniLM) → UMAP (5-d)", "→ K-means for each candidate K", "→ c-TF-IDF terms (eq. 2)"], "B")
path([P("fA", "b"), P("eA", "t")]); path([P("fB", "b"), P("eB", "t")])
box("npmi", XM, r2, ["NPMI coherence per K, per track", "(eqs. 3, 4); K* = argmax"], "M", w=3.0)
yj = P("npmi", "t")[1] + 0.2
path([P("eA", "b"), (XA, yj), (XM, yj)], head=False); path([P("eB", "b"), (XB, yj), (XM, yj)], head=False)
path([(XM, yj), P("npmi", "t")])
box("d2", XC, r2, ["Maximum inside the", "scanned range?"], "D", w=2.5, kind="dec")
path([P("npmi", "r"), P("d2", "l")])
path([P("d2", "r"), (10.3, r2), (10.3, r1), P("eB", "r")], dashed=True, lab="no: widen K range", lab_at=2, lab_off=(0, 0.14))
box("fit", XC, r3, ["Final model at K*", "(A: K* = 14; B: K* = 15)"], "M")
path([P("d2", "b"), P("fit", "t")], lab="yes", lab_off=(0.25, 0))
box("map", XB, r3, ["Theory-guided topic → dimension", "mapping; shares (eq. 5)"], "L")
path([P("fit", "l"), P("map", "r")])
box("d3", XB, r4 - 0.05, ["Assignment", "unambiguous?"], "D", w=2.3, kind="dec")
path([P("map", "b"), P("d3", "t")])
box("insp", XA, r4 - 0.05, ["Inspect sampled documents;", "reassign and record"], "G", w=2.5)
path([P("d3", "l"), P("insp", "r")], lab="no")
path([P("insp", "t"), (XA, r3), P("map", "l")], dashed=True, lab="re-map", lab_at=0, lab_off=(-0.3, 0))

# ---------------- Stage 3
stage(6.4, 3.95, "Stage 3   Morphological matrix")
s1, s2 = 5.6, 4.6
box("dims", XB, s1, ["9 dimensions (5 technological +", "4 experiential), shares, sentiment"], "L", kind="data", w=2.65)
path([P("d3", "b"), P("dims", "t")], lab="yes", lab_off=(0.25, 0))
box("attr", XC, s1, ["High c-TF-IDF terms per dimension", "→ merge synonyms → 4 attributes"], "L", w=2.75)
path([P("dims", "r"), P("attr", "l")])
box("d4", XC, s2, ["Attributes distinct", "and traceable?"], "D", w=2.4, kind="dec")
path([P("attr", "b"), P("d4", "t")])
path([P("d4", "r"), (10.3, s2), (10.3, s1), P("attr", "r")], dashed=True, lab="no", lab_at=1, lab_off=(0, 0), rot=90)
box("mat", XB, s2, ["Dual-track matrix, 9 × 4", "4^9 combinations (eq. 6)"], "M", kind="data", bold_first=True)
path([P("d4", "l"), P("mat", "r")], lab="yes")

# ---------------- Stage 4
stage(3.8, 0.75, "Stage 4   Generation and validation")
t1, t2, t3 = 3.0, 2.0, 1.25
box("prm", XB, t1, ["Condition-controlled prompts: dual-", "track / technology-push / unconstrained"], "E", w=2.75)
path([P("mat", "b"), P("prm", "t")])
box("gen", XC, t1, ["Turn 1: generate 9 candidates", "under the matrix constraints"], "E")
path([P("prm", "r"), P("gen", "l")])
box("d5", XC, t2, ["Constraints", "satisfied?"], "D", w=2.2, kind="dec")
path([P("gen", "b"), P("d5", "t")])
path([P("d5", "r"), (10.3, t2), (10.3, t1), P("gen", "r")], dashed=True, lab="no", lab_at=1, lab_off=(0, 0), rot=90)
box("rank", XB, t2, ["Turn 2: self-score C1-C3 (eq. 7);", "top 3 → concept sheets"], "E")
path([P("d5", "l"), P("rank", "r")], lab="yes")
box("eval", XA, t2, ["9 blinded sheets → expert", "panel (N = 20); ICC, Friedman"], "E", w=2.6)
path([P("rank", "l"), P("eval", "r")])
box("end", XA, t3 - 0.05, ["End: screened concepts + evidence"], "G", w=2.9, kind="term")
path([P("eval", "b"), P("end", "t")])
path([P("eval", "l"), (0.95, t2), (0.95, s2), (XB - 1.6, s2), P("mat", "l")], dashed=True,
     lab="revise constraints / attributes", lab_at=1, lab_off=(0, 0), rot=90)

# ---------------- legend
ly = 0.38; lx = 0.9
def leg(x, kind, c, lab):
    if kind == "proc":
        ax.add_patch(FancyBboxPatch((x, ly - 0.11), 0.42, 0.22, boxstyle="round,pad=0,rounding_size=0.04", fc=COL[c][0], ec=COL[c][1], lw=1))
    elif kind == "dec":
        ax.add_patch(Polygon([(x + 0.21, ly + 0.14), (x + 0.42, ly), (x + 0.21, ly - 0.14), (x, ly)], fc=COL["D"][0], ec=COL["D"][1], lw=1))
    elif kind == "data":
        ax.add_patch(Polygon([(x + 0.08, ly + 0.11), (x + 0.48, ly + 0.11), (x + 0.4, ly - 0.11), (x, ly - 0.11)], fc=COL[c][0], ec=COL[c][1], lw=1))
    elif kind in ("solid", "dash"):
        ax.plot([x, x + 0.45], [ly, ly], color=INK, lw=1.15, ls="-" if kind == "solid" else (0, (4, 2.5)))
    ax.text(x + 0.56, ly, lab, fontsize=FS - 0.6, va="center")
for x, k, c, l in [(lx, "proc", "G", "process"), (lx + 1.45, "dec", "D", "decision"), (lx + 2.95, "data", "G", "data / artefact"),
                   (lx + 4.85, "solid", "G", "forward path"), (lx + 6.5, "dash", "G", "feedback / iteration")]:
    leg(x, k, c, l)
for i, (c, l) in enumerate([("A", "Track A"), ("B", "Track B"), ("M", "model selection / matrix"), ("L", "mapping / attributes"), ("E", "generation / validation")]):
    x = lx + [0, 1.3, 2.6, 4.75, 6.75][i]
    ax.add_patch(FancyBboxPatch((x, -0.06 - 0.08), 0.3, 0.16, boxstyle="round,pad=0,rounding_size=0.03", fc=COL[c][0], ec=COL[c][1], lw=1))
    ax.text(x + 0.42, -0.06, l, fontsize=FS - 0.8, va="center", color="#444")
fig.savefig(OUT); print("saved")
