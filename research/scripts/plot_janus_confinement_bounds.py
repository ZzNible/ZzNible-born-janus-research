#!/usr/bin/env python3
"""Figure of research/derivations/2026-12-15_negative_mass_cannot_replace_dark_matter.md.

Reads the numbers written by janus_confinement_bounds.py and draws the measured ratio
"dynamical mass / visible mass" of the Milky Way and of massive clusters against the ceilings that
any arrangement of negative mass allows in Janus.

Usage:  python3 plot_janus_confinement_bounds.py \
            --results ../data/2026-12-15_janus_confinement_bounds.json --out figure.png
Needs:  matplotlib.  Labels are in French, as in the committed figure.
"""
import argparse
import json

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

STYLE = {"font.size": 9, "axes.titlesize": 9, "axes.labelsize": 9, "legend.fontsize": 8,
         "xtick.labelsize": 7, "ytick.labelsize": 7, "axes.spines.top": False, "axes.spines.right": False,
         "xtick.direction": "out", "ytick.direction": "out", "savefig.dpi": 400, "savefig.bbox": "tight",
         "savefig.pad_inches": 0.1, "legend.frameon": False, "axes.titlelocation": "left",
         "axes.titleweight": "normal", "axes.linewidth": 0.6, "lines.linewidth": 1.5,
         "xtick.major.size": 3, "xtick.major.width": 0.6, "ytick.major.size": 3, "ytick.major.width": 0.6,
         "pdf.fonttype": 42}
BLUE, RED, SHADE = "#2F5597", "#B23A2E", "#C9D6E8"


def main(results, out):
    plt.rcParams.update(STYLE)
    d = json.load(open(results))
    need, ceil = d["O1_MW_needed"], d["ceilings"]
    rows = ["Voie lactée, < 40 kpc\n(amas globulaires)", "Amas massifs, < r500\n(rayons X)",
            "Amas massifs, < r500\n(lentille faible)"]
    y = [2, 1, 0]
    fig, ax = plt.subplots(figsize=(7.2, 2.5))
    ax.axvspan(0, ceil["absolute"], color=SHADE, lw=0, zorder=0)
    styles = [(ceil["isotropic"], "-", 1.4, "plafond exact (traceurs moyennés) : 1"),
              (ceil["milky_way_like"], (0, (4, 2)), 1.1, "plafond, baryons concentrés : 1,37"),
              (ceil["absolute"], (0, (1, 1.5)), 1.1, "plafond, pire cas absolu : 3")]
    for xv, ls, lw, _ in styles:
        ax.axvline(xv, color=BLUE, lw=lw, ls=ls, zorder=1)
    ax.plot([need["generous_minus_1sigma"], need["realistic"]], [y[0], y[0]], color=RED, lw=1.2, zorder=2)
    ax.plot(need["realistic"], y[0], "o", color=RED, ms=6, zorder=3)
    ax.plot(need["generous_minus_1sigma"], y[0], "o", mfc="white", mec=RED, mew=1.3, ms=6, zorder=3)
    ax.plot(d["O1_cluster_ratio_xray"], y[1], "o", color=RED, ms=6, zorder=3)
    ax.plot(d["O1_cluster_ratio_wl"], y[2], "o", color=RED, ms=6, zorder=3)
    ax.set_yticks(y, rows)
    ax.set_xlim(0, 11)
    ax.set_ylim(-0.6, 3.35)
    ax.set_xticks(range(0, 12))
    ax.set_xlabel("masse dynamique / masse visible")
    ax.set_title("Aucune disposition de masse négative n'atteint les masses mesurées", loc="left")
    ax.text(need["realistic"] + 0.25, y[0], "estimation réaliste", fontsize=7, color=RED, va="center")
    ax.text(need["generous_minus_1sigma"] + 0.1, y[0] - 0.33, "hypothèses les plus\nfavorables à Janus",
            fontsize=7, color=RED, va="top")
    ax.text(2.2, -0.5, "permis par\nJanus", fontsize=7, color=BLUE, ha="center", va="bottom")
    ax.legend([Line2D([], [], color=BLUE, lw=lw, ls=ls) for _, ls, lw, _ in styles], [s[3] for s in styles],
              loc="upper right", bbox_to_anchor=(1.0, 1.02), fontsize=7, handlelength=2.6, borderaxespad=0.1)
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    fig.savefig(out)
    plt.close(fig)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--results", default="research/data/2026-12-15_janus_confinement_bounds.json")
    p.add_argument("--out", default="janus_confinement_plafonds.png")
    a = p.parse_args()
    main(a.results, a.out)
