# -*- coding: utf-8 -*-
"""
Step 6: Manuscript figures from the rebuilt pipeline.

  fig2_coherence.png   - NPMI coherence vs K, both tracks (replaces Figs 2-3)
  fig4_twotrack.png    - descriptive two-track comparison (replaces the
                         radar/gap-score figure; no cross-track arithmetic)
  fig_flow.png         - data preparation flow (PRISMA-style), both tracks

No titles inside figures (captions carry titles). 16.5 cm width class.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output"
FIG = OUT / "figures"
FIG.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "Arial", "font.size": 9.5, "axes.spines.top": False,
    "axes.spines.right": False, "axes.axisbelow": True,
    "axes.grid": True, "axes.grid.axis": "y", "grid.linestyle": "--",
    "grid.alpha": 0.35, "figure.dpi": 300, "savefig.dpi": 300,
    "savefig.bbox": "tight"})

C_TECH = "#2563a8"   # supply / Track A
C_USER = "#c0394b"   # discourse / Track B
C_GREY = "#9aa0a6"
C_POS, C_NEU, C_NEG = "#2f7d5e", "#c9cdd3", "#b3413f"

# ---- fig2: coherence curves ---------------------------------------------
ca = pd.read_csv(OUT / "trackA_coherence_curve.csv")
cb = pd.read_csv(OUT / "trackB_coherence_curve.csv")
fig, axes = plt.subplots(1, 2, figsize=(6.5, 2.6))
for ax, cur, col, lab in ((axes[0], ca, C_TECH, "Track A (patents)"),
                          (axes[1], cb, C_USER, "Track B (comments)")):
    ax.plot(cur["K"], cur["coherence_npmi"], "-o", color=col, ms=3.5, lw=1.4)
    k_star = int(cur.loc[cur["coherence_npmi"].idxmax(), "K"])
    y_star = cur["coherence_npmi"].max()
    ax.scatter([k_star], [y_star], s=70, facecolor="none",
               edgecolor="#333333", lw=1.4, zorder=5)
    ax.annotate(f"K* = {k_star}", (k_star, y_star),
                xytext=(10, -14), textcoords="offset points", fontsize=9)
    ax.set_xlabel("Number of topics (K)")
    ax.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))
    ax.set_title(lab, fontsize=9.5, loc="left", pad=8)
axes[0].set_ylabel("NPMI coherence")
fig.tight_layout()
fig.savefig(FIG / "fig2_coherence.png"); plt.close(fig)
print("fig2_coherence.png")

# ---- fig4: descriptive two-track comparison ------------------------------
dimA = pd.read_csv(OUT / "trackA_dimensions.csv").sort_values("share")
dimB = pd.read_csv(OUT / "trackB_dimensions.csv").sort_values("share")
sent = pd.read_csv(OUT / "trackB_dim_sentiment.csv")

fig, axes = plt.subplots(1, 3, figsize=(9.6, 2.9),
                         gridspec_kw={"width_ratios": [1, 1, 1.15]})

ax = axes[0]
ax.barh(dimA["dimension"], dimA["share"], color=C_TECH, edgecolor="white")
for y, v in enumerate(dimA["share"]):
    ax.text(v + 0.8, y, f"{v:.1f}%", va="center", fontsize=8.5)
ax.set_xlabel("Share of patent corpus (%)")
ax.set_xlim(0, dimA["share"].max() * 1.22)
ax.grid(axis="x", linestyle="--", alpha=0.35); ax.grid(axis="y", visible=False)
ax.set_title("a  Technology supply (Track A)", fontsize=9.5, loc="left", pad=4)

ax = axes[1]
ax.barh(dimB["dimension"], dimB["share"], color=C_USER, edgecolor="white")
for y, v in enumerate(dimB["share"]):
    ax.text(v + 1.2, y, f"{v:.1f}%", va="center", fontsize=8.5)
ax.set_xlabel("Share of comment corpus (%)")
ax.set_xlim(0, dimB["share"].max() * 1.22)
ax.grid(axis="x", linestyle="--", alpha=0.35); ax.grid(axis="y", visible=False)
ax.set_title("b  Public discourse (Track B)", fontsize=9.5, loc="left", pad=4)

ax = axes[2]
s = sent.set_index("dimension").loc[
    ["Projection", "Acceptance", "Task needs", "Interaction"]]
left = np.zeros(len(s))
for col, c in (("positive", C_POS), ("neutral", C_NEU), ("negative", C_NEG)):
    ax.barh(s.index, s[col], left=left, color=c, edgecolor="white", label=col)
    left += s[col].values
for y, v in enumerate(s["negative"]):
    ax.text(101, y, f"neg {v:.0f}%", va="center", fontsize=8, color=C_NEG)
ax.set_xlim(0, 118); ax.set_xlabel("VADER sentiment (%)")
ax.invert_yaxis()
ax.grid(axis="x", linestyle="--", alpha=0.35); ax.grid(axis="y", visible=False)
ax.legend(frameon=False, fontsize=8, loc="lower right",
          bbox_to_anchor=(1.0, -0.52), ncol=3)
ax.set_title("c  Sentiment by discourse dimension", fontsize=9.5, loc="left", pad=4)

fig.tight_layout()
fig.savefig(FIG / "fig4_twotrack.png"); plt.close(fig)
print("fig4_twotrack.png")

# ---- fig_flow: data preparation workflow (manuscript Figure 2) ----------
plt.rcdefaults()
plt.rcParams.update({"font.family": "Arial", "savefig.dpi": 300, "savefig.bbox": "tight"})
from matplotlib.patches import FancyBboxPatch
INK = "#3a3a3a"
A = ("#e3edf8", "#2563a8"); B = ("#f9e6e7", "#c0394b")
TRACKS = [
 ("Track A: invention patents", A, [
   ("WINTELIPS export", "2,638 records", None),
   ("Application date 2020-2024", "1,531", "1,107 outside 2020-2024"),
   ("Invention patents only", "1,330", "201 design rights"),
   ("Family deduplication", "893", "437 family duplicates"),
   ("Relevance screening", "824 valid patents", "69 not relevant")]),
 ("Track B: YouTube comments", B, [
   ("Top-level comments, 4 official\nvideos (YouTube Data API v3)", "3,484 comments", None),
   ("Non-empty, ≥ 3 tokens,\nHTML and URLs removed", "3,250", "234 empty or too short"),
   ("English only\n(seeded language detector)", "2,787", "463 non-English"),
   ("Spam and self-promotion filter", "2,775 valid comments", "12 spam / promotion")]),
]
fig, ax = plt.subplots(figsize=(10.3, 6.4)); ax.set_xlim(0, 10.3); ax.set_ylim(0, 6.4); ax.axis("off")
BW, BH, TOP, STEP = 2.75, 0.84, 5.6, 1.22
for k, (title, (fc, ec), steps) in enumerate(TRACKS):
    x0 = 0.15 + k * 5.15; cx = x0 + BW / 2
    ax.text(x0, 6.25, title, fontsize=10.5, fontweight="bold", color=ec, va="center")
    for i, (lab, cnt, excl) in enumerate(steps):
        cy = TOP - i * STEP
        last = i == len(steps) - 1
        ax.add_patch(FancyBboxPatch((x0, cy - BH / 2), BW, BH, boxstyle="round,pad=0,rounding_size=0.07",
                                    fc=fc if (i == 0 or last) else "white", ec=ec, lw=1.6 if last else 1.2, zorder=3))
        nl = lab.count("\n")
        ax.text(cx, cy + 0.14 + 0.02 * nl, lab, ha="center", va="center", fontsize=8.3, zorder=4, linespacing=1.15)
        ax.text(cx, cy - 0.24 - 0.04 * nl, cnt, ha="center", va="center", fontsize=9.2, fontweight="bold", color=ec, zorder=4)
        if excl:
            ya, yb = cy + STEP - BH / 2, cy + BH / 2
            ax.annotate("", xy=(cx, yb), xytext=(cx, ya),
                        arrowprops=dict(arrowstyle="-|>,head_length=0.5,head_width=0.25", color=INK, lw=1.2, shrinkA=0, shrinkB=0))
            ym = (ya + yb) / 2
            ax.plot([cx, cx + BW / 2 + 0.2], [ym, ym], color="#9a9a9a", lw=0.9, zorder=2)
            ax.add_patch(FancyBboxPatch((cx + BW / 2 + 0.2, ym - 0.15), 1.95, 0.3, boxstyle="round,pad=0,rounding_size=0.05",
                                        fc="#f4f4f4", ec="#b5b5b5", lw=0.8, zorder=3))
            ax.text(cx + BW / 2 + 0.28, ym, "− " + excl, ha="left", va="center", fontsize=7.4, color="#444", zorder=4)
fig.savefig(FIG / "fig_flow.png"); plt.close(fig)
print("fig_flow.png")
