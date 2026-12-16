#!/usr/bin/env python3
"""Figure of research/derivations/2026-12-16_what_janus_expansion_would_need.md.

Reads the numbers written by janus_expansion_requirements.py (no data file needed).
Panel a: comoving expansion speed from the DESI DR2 radial BAO, relative to z = 0.934, against the ceiling that
the matter or radiation of the other sheet allows when the baryons are the only attractive matter.
Panel b: the felt negative density (divided by (1+z)^2, relative to today) that the data would need, against
Petit's negative dust.  Panel c: chi-square difference to flat LCDM as a function of the attractive matter.

Usage:  python3 plot_janus_expansion_requirements.py \
            --results ../data/2026-12-16_janus_expansion_requirements.json --out figure.png
Needs:  numpy, matplotlib.  Labels are in French, as in the committed figure.
"""
import argparse
import json

import matplotlib
import matplotlib.ticker

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

STYLE = {"font.size": 9, "axes.titlesize": 9, "axes.labelsize": 9, "legend.fontsize": 8,
         "xtick.labelsize": 7, "ytick.labelsize": 7, "axes.spines.top": False, "axes.spines.right": False,
         "xtick.direction": "out", "ytick.direction": "out", "savefig.dpi": 400, "savefig.bbox": "tight",
         "savefig.pad_inches": 0.1, "legend.frameon": False, "axes.titlelocation": "left",
         "axes.titleweight": "normal", "axes.linewidth": 0.6, "lines.linewidth": 1.5,
         "xtick.major.size": 3, "xtick.major.width": 0.6, "ytick.major.size": 3, "ytick.major.width": 0.6,
         "pdf.fonttype": 42}
BLUE, RED, GREY, DARK, ORANGE = "#2F5597", "#B23A2E", "#6B6B6B", "#222222", "#C26A00"
OMR = 9.1e-5
OB = 0.02237/0.6736**2


def draw(d):
    """Return the figure; the caller sets the style and saves it."""
    k1, k2, k3, f3 = d["K1"], d["K2"], d["K3"], d["F3"]
    fig, (ax, bx, cx) = plt.subplots(1, 3, figsize=(7.2, 2.75),
                                     gridspec_kw=dict(width_ratios=[1, 1, 1.05], wspace=0.62))
    # a: ceiling
    z = np.array(d["desi_adot_ratio"]["z"])
    r = np.array(d["desi_adot_ratio"]["ratio"])
    e = np.array(d["desi_adot_ratio"]["err"])
    Om = d["lcdm"]["Om"]
    zz = np.linspace(0.3, 2.5, 441)
    E = lambda x: np.sqrt(Om*(1 + x)**3 + OMR*(1 + x)**4 + 1 - Om - OMR)
    ax.plot(zz, (E(zz)/(1 + zz))/(E(0.934)/1.934), color=GREY, lw=1.3)
    ax.plot(zz, np.sqrt((1 - 0.174*zz)/(1 - 0.174*0.934)), color=RED, lw=1.5)
    zc = np.linspace(0.934, 2.5, 200)
    Xf = k1["X"]
    ceil = np.sqrt(1 + (OB*(zc - 0.934) + OMR*((1 + zc)**2 - 1.934**2))/Xf)
    ax.fill_between(zc, ceil, 1.3, color="#E6E6E6", lw=0, zorder=0)
    ax.plot(zc, ceil, color=DARK, lw=1.3, ls=(0, (4, 2)))
    m = np.abs(z - 0.934) > 1e-6
    ax.errorbar(z[m], r[m], yerr=e[m], fmt="o", color=BLUE, ms=4, capsize=2, lw=1.0, zorder=3)
    ax.plot(0.934, 1.0, "o", mfc="white", mec=BLUE, mew=1.1, ms=4, zorder=3)
    ax.set_xlim(0.3, 2.5)
    ax.set_ylim(0.8, 1.3)
    ax.set_xlabel("décalage vers le rouge z")
    ax.set_ylabel("vitesse d'expansion relative")
    ax.set_title("Freinage hors de portée", loc="left")
    ax.text(1.0, 1.255, "hors de portée", color=GREY, fontsize=7, ha="left", va="center")
    ax.text(2.47, 1.06, "plafond", color=DARK, fontsize=7, ha="right", va="bottom")
    ax.text(1.6, 0.87, "Janus publié", color=RED, fontsize=7, ha="center", va="top")
    ax.text(1.55, 1.16, "ΛCDM", color=GREY, fontsize=7, ha="right", va="center")
    ax.text(0.33, 0.815, "DESI DR2", color=BLUE, fontsize=7, ha="left", va="bottom")
    # b: needed negative history
    zb = np.array(k3["z"])
    bx.axhline(0, color=GREY, lw=0.6)
    bx.plot(zb, np.array(k3["G_lcdm"]), color=BLUE, lw=1.6)
    zn = np.array(k2["12 nodes"]["nodes"])
    En = np.array(k2["12 nodes"]["E_nodes"])
    Gn = 1 + OB*zn + OMR*((1 + zn)**2 - 1) - (En/(1 + zn))**2
    bx.plot(zn, Gn, "o", mfc="white", mec=BLUE, mew=1.0, ms=3.5, zorder=3)
    bx.plot(zb, (OB - 2*(-0.087))*zb, color=RED, lw=1.5)
    bx.set_xlim(0, 2.4)
    bx.set_ylim(-0.12, 0.65)
    bx.set_xlabel("décalage vers le rouge z")
    bx.set_ylabel("densité négative ressentie / (1+z)²")
    bx.set_title("Il faudrait une bosse", loc="left")
    bx.text(0.05, 0.50, "requis par\nles données", color=BLUE, fontsize=7, ha="left", va="top")
    bx.text(2.38, 0.645, "matière négative\n(Janus publié)", color=RED, fontsize=7, ha="right", va="top")
    bx.text(0.05, -0.105, "écart à aujourd'hui", color=GREY, fontsize=7, ha="left", va="bottom")
    # c: attractive matter needed
    for key, lab, mk, col in (("11", "libre, 11 nœuds", "o", BLUE), ("21", "libre, 21 nœuds", "s", BLUE)):
        xs = np.array(sorted(float(v) for v in f3[key]))
        ys = np.array([f3[key][f"{v:.3f}"] for v in xs])
        cx.plot(xs, ys, color=col, lw=0.9, marker=mk, ms=3.5, mfc=col if key == "11" else "white", mec=col, mew=1.0,
                label=lab)
    xs = np.array(sorted(float(v) for v in f3["cpl"]))
    ys = np.array([f3["cpl"][f"{v:.3f}"]["delta"] for v in xs])
    cx.plot(xs, ys, color=ORANGE, lw=0.9, marker="^", ms=3.8, label="fluide w0–wa")
    cx.axvspan(0.04, 0.07, color="#E6E6E6", lw=0, zorder=0)
    cx.axvline(k1["OmM_needed_2sigma"], color=DARK, lw=0.9, ls=(0, (4, 2)))
    cx.axhline(0, color=GREY, lw=0.6)
    cx.set_xscale("log")
    cx.set_xlim(0.035, 10)
    cx.set_ylim(-40, 480)
    cx.set_xticks([0.05, 0.2, 1, 5], ["0,05", "0,2", "1", "5"])
    cx.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    cx.set_xlabel(r"matière attractive $\Omega_\mathrm{M}$")
    cx.set_ylabel("écart de χ² avec ΛCDM plat")
    cx.set_title("Baryons insuffisants", loc="left")
    cx.text(0.052, 150, "baryons", color=GREY, fontsize=7, ha="center", va="center", rotation=90)
    cx.text(k1["OmM_needed_2sigma"]/1.08, 455, "plafond DESI", color=DARK, fontsize=7, ha="right", va="top",
            rotation=90)
    cx.legend(loc="upper right", fontsize=7, handletextpad=0.3, borderaxespad=0.1, handlelength=1.6)
    for a_, l_, dx in ((ax, "a", -0.27), (bx, "b", -0.27), (cx, "c", -0.30)):
        a_.text(dx, 1.03, l_, transform=a_.transAxes, fontweight="bold", fontsize=10, ha="left", va="bottom")
    return fig


def main(results, out):
    plt.rcParams.update(STYLE)
    fig = draw(json.load(open(results)))
    fig.savefig(out)
    plt.close(fig)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--results", default="research/data/2026-12-16_janus_expansion_requirements.json")
    p.add_argument("--out", default="janus_ce_qu_il_faudrait.png")
    a = p.parse_args()
    main(a.results, a.out)
