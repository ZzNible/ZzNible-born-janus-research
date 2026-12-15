#!/usr/bin/env python3
"""Figure of research/derivations/2026-12-15_janus_cosmology_against_modern_data.md.

Reads the numbers written by janus_cosmology_modern_data.py (no data file needed).
Panel a: comoving expansion speed adot(z) from the DESI DR2 radial BAO, relative to z = 0.934, against the
Janus solution with Petit's q0 = -0.087 and flat LCDM.  Panel b: chi-square difference to flat LCDM.

Usage:  python3 plot_janus_cosmology_modern_data.py \
            --results ../data/2026-12-15_janus_cosmology_modern_data.json --out figure.png
Needs:  numpy, matplotlib.  Labels are in French, as in the committed figure.
"""
import argparse
import json

import matplotlib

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
BLUE, RED, GREY = "#2F5597", "#B23A2E", "#6B6B6B"
OMR = 9.1e-5


def main(results, out):
    plt.rcParams.update(STYLE)
    d = json.load(open(results))
    k = d["K1"]
    z, rel, err, zref = np.array(k["z"]), np.array(k["adot_rel"]), np.array(k["adot_rel_err"]), k["reference_z"]
    Om = d["fits"]["DESI DR2 BAO"]["Om_lcdm"]
    zz = np.linspace(0, 2.5, 501)
    E = lambda x: np.sqrt(Om*(1 + x)**3 + OMR*(1 + x)**4 + 1 - Om - OMR)
    lcdm = (E(zz)/(1 + zz))/(E(zref)/(1 + zref))
    janus = np.sqrt((1 - 0.174*zz)/(1 - 0.174*zref))
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.2, 3.0), gridspec_kw=dict(width_ratios=[1, 1.15], wspace=0.62))
    ax.plot(zz, lcdm, color=GREY, lw=1.4)
    ax.plot(zz, janus, color=RED, lw=1.6)
    m = np.abs(z - zref) > 1e-6
    ax.errorbar(z[m], rel[m], yerr=err[m], fmt="o", color=BLUE, ms=4.5, capsize=2, lw=1.1, zorder=3)
    ax.plot(zref, 1.0, "o", mfc="white", mec=BLUE, mew=1.2, ms=4.5, zorder=3)
    ax.set_xlim(0, 2.5)
    ax.set_ylim(0.78, 1.25)
    ax.set_xlabel("décalage vers le rouge z  (passé vers la droite)")
    ax.set_ylabel("vitesse d'expansion relative")
    ax.set_title("Dans le passé, l'expansion freinait", loc="left")
    ax.text(0.95, 0.86, "Janus, q0 de Petit", color=RED, fontsize=7, ha="left", va="top")
    ax.text(1.62, 1.215, "ΛCDM", color=GREY, fontsize=7, ha="left", va="center")
    ax.text(0.05, 0.80, "mesures DESI DR2", color=BLUE, fontsize=7, ha="left", va="bottom")
    ax.text(-0.18, 1.02, "a", transform=ax.transAxes, fontweight="bold", fontsize=10, ha="left", va="bottom")
    f = d["fits"]
    rows = [("JLA (données de Petit)", "JLA"), ("Union3", "Union3"), ("DES-SN5YR", "DES-SN5YR"),
            ("DES-Dovekie", "DES-Dovekie"), ("Pantheon+", "Pantheon+"), ("DESI DR2 (BAO)", "DESI DR2 BAO"),
            ("Pantheon+ et DESI", "Pantheon+ + DESI")]
    yy = np.arange(len(rows))[::-1]
    for (lab, key), yi in zip(rows, yy):
        best, pet = max(f[key]["delta_janus"], 1.0), f[key]["delta_petit"]
        bx.plot([best, pet], [yi, yi], color="#BFBFBF", lw=0.8, zorder=1)
        bx.plot(best, yi, "o", color=RED, ms=5, zorder=3)
        bx.plot(pet, yi, "o", mfc="white", mec=RED, mew=1.2, ms=5, zorder=3)
    bx.set_xscale("log")
    bx.set_xlim(3, 8000)
    bx.set_yticks(yy, [r[0] for r in rows])
    bx.tick_params(axis="y", length=0)
    bx.spines["left"].set_visible(False)
    bx.axvline(10, color=GREY, lw=0.8, ls=(0, (1, 1.5)), zorder=0)
    bx.set_xlabel("écart de χ² avec ΛCDM (Janus moins bon)")
    bx.set_title("Janus moins bon que ΛCDM partout", loc="left")
    bx.set_ylim(-0.75, len(rows) - 0.4)
    bx.text(11, -0.72, "écart 10 : 150 fois\nmoins vraisemblable", fontsize=7, color=GREY, va="bottom", ha="left")
    bx.plot([], [], "o", color=RED, ms=5, label="meilleur q0 de Janus")
    bx.plot([], [], "o", mfc="white", mec=RED, mew=1.2, ms=5, label="q0 = −0,087 (Petit)")
    bx.legend(loc="upper right", fontsize=7, handletextpad=0.3, borderaxespad=0.1)
    bx.text(-0.42, 1.02, "b", transform=bx.transAxes, fontweight="bold", fontsize=10, ha="left", va="bottom")
    fig.savefig(out)
    plt.close(fig)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--results", default="research/data/2026-12-15_janus_cosmology_modern_data.json")
    p.add_argument("--out", default="janus_cosmologie_donnees_2025.png")
    a = p.parse_args()
    main(a.results, a.out)
