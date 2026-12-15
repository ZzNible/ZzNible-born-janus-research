#!/usr/bin/env python3
"""Figure of research/derivations/2026-12-15_void_lensing_bound_on_compact_negative_mass.md.

Reads the output of void_lensing_compact_bound.py and the void template of the public SDSS
void-lensing release (https://github.com/pmelchior/void-lensing, MIT licence).

Usage:  python3 plot_void_lensing_compact_bound.py --results void_lensing_compact_bound.json \
            --data /path/to/void-lensing --out figure.png
Needs:  numpy, matplotlib.  Labels are in French, as in the committed figure.
"""
import argparse
import json
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator

STYLE = {"font.size": 9, "axes.titlesize": 9, "axes.labelsize": 9, "legend.fontsize": 8,
         "xtick.labelsize": 7, "ytick.labelsize": 7, "axes.spines.top": False, "axes.spines.right": False,
         "xtick.direction": "out", "ytick.direction": "out", "savefig.dpi": 400, "savefig.bbox": "tight",
         "savefig.pad_inches": 0.1, "legend.frameon": False, "axes.titlelocation": "left",
         "axes.titleweight": "normal", "axes.linewidth": 0.6, "lines.linewidth": 1.5,
         "xtick.major.size": 3, "xtick.major.width": 0.6, "ytick.major.size": 3, "ytick.major.width": 0.6,
         "pdf.fonttype": 42}
RHO_MEAN = 0.30 * 0.2775          # mean matter density, 1e12 h^2 Msun / Mpc^3 (Omega_m = 0.30 convention)
DEFICIT, NEEDED = 0.055, 0.0154   # UNIONS integrated deficit within R_v; Janus minimum within 0.5 R_v
BLUE, PURPLE, WARM, GREY = "#0B5FA5", "#6A3D9A", "#8F3B0A", "#6B6B6B"


def main(results, data_dir, out):
    plt.rcParams.update(STYLE)
    res = json.load(open(results))
    model = np.loadtxt(os.path.join(data_dir, "data", "DSigma_LW12_PM.dat"))
    rad = res["radial"]
    x = np.array([r["x_mean"] for r in rad])
    eta = np.array([r["eta"] for r in rad])
    err = np.array([r["eta_err"] for r in rad])
    gau = res["families"]["gaussian s"]["weighted, all voids"]["rows"]
    bal = res["families"]["ball c"]["weighted, all voids"]["rows"]
    s_val, lim_s = np.array([r["scale"] for r in gau]), np.array([r["eta_up95"] for r in gau])
    c_val, lim_c = np.array([r["scale"] for r in bal]), np.array([r["eta_up95"] for r in bal])
    xs = np.geomspace(0.005, 2.0, 300)
    void_eq = -0.75 * xs**2 * res["void_only"]["A"] * np.interp(xs, model[:, 0], model[:, 1]) / RHO_MEAN

    comma = FuncFormatter(lambda v, p: f"{v:g}".replace(".", ","))
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.3), gridspec_kw={"wspace": 0.5})

    # panel a: central mass that would by itself give the shear measured at each radius
    a.axhline(0, color=GREY, lw=0.6, zorder=1)
    h_def = a.axhline(DEFICIT, color=WARM, lw=1.2, ls="--", zorder=2)
    h_void, = a.plot(xs, void_eq, color=GREY, lw=1.2, ls="-.", zorder=2)
    h_dat = a.errorbar(x, eta, yerr=err, fmt="o", color=BLUE, ms=4, lw=1.0, capsize=2, zorder=3)
    a.set_xscale("log"); a.set_xlim(0.004, 3.2); a.set_ylim(-0.29, 0.37)
    a.xaxis.set_major_locator(FixedLocator([0.01, 0.1, 1])); a.xaxis.set_major_formatter(comma)
    a.xaxis.set_minor_locator(NullLocator())
    a.yaxis.set_major_locator(FixedLocator([-0.2, -0.1, 0, 0.1, 0.2, 0.3])); a.yaxis.set_major_formatter(comma)
    a.set_xlabel("Distance au centre du vide, r / R$_v$")
    a.set_ylabel("Masse centrale équivalente\n(fraction de la masse moyenne du vide)")
    a.set_title("Pas de masse compacte détectée")
    a.legend([h_dat, h_def, h_void],
             ["mesures SDSS, 901 vides", "si tout le déficit était au centre", "vide étendu (meilleur ajustement)"],
             loc="upper left", handlelength=2.2, borderaxespad=0.2, labelspacing=0.3)
    a.text(-0.27, 1.02, "a", transform=a.transAxes, fontsize=10, fontweight="bold", ha="left", va="bottom")

    # panel b: 95 % upper limit against the scale of the negative mass, two shapes
    b.axhline(DEFICIT, color=WARM, lw=1.2, ls="--", zorder=2)
    b.axhline(NEEDED, color=WARM, lw=1.2, ls=":", zorder=2)
    b.plot(s_val, lim_s, "-o", color=BLUE, ms=4, lw=1.4, zorder=3)
    b.plot(c_val, lim_c, "-s", color=PURPLE, ms=3.6, lw=1.4, zorder=3)
    b.set_xscale("log"); b.set_yscale("log"); b.set_xlim(0.017, 1.15); b.set_ylim(0.0015, 3.0)
    b.xaxis.set_major_locator(FixedLocator([0.02, 0.05, 0.1, 0.2, 0.5, 1])); b.xaxis.set_major_formatter(comma)
    b.xaxis.set_minor_locator(NullLocator())
    b.yaxis.set_major_locator(FixedLocator([0.01, 0.1, 1])); b.yaxis.set_major_formatter(comma)
    b.yaxis.set_minor_locator(NullLocator())
    b.set_xlabel("Échelle de la masse négative\n(fraction du rayon du vide)")
    b.set_ylabel("Masse maximale permise à 95 %\n(fraction de la masse moyenne du vide)")
    b.set_title("Concentrée, elle doit être petite")
    b.text(0.0185, 1.0, "exclu au-dessus\nde chaque courbe", color="black", fontsize=8, ha="left", va="center")
    b.text(0.27, 0.35, "nuage ou\ndécentrage", color=BLUE, fontsize=8, ha="right", va="center")
    b.text(0.45, 0.028, "boule\nuniforme", color=PURPLE, fontsize=8, ha="left", va="center")
    b.text(0.0185, DEFICIT * 1.17, "déficit total d'un vide", color=WARM, fontsize=8, ha="left", va="bottom")
    b.text(1.12, NEEDED / 1.22, "minimum requis", color=WARM, fontsize=8, ha="right", va="top")
    b.text(-0.27, 1.02, "b", transform=b.transAxes, fontsize=10, fontweight="bold", ha="left", va="bottom")

    fig.savefig(out)
    plt.close(fig)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", required=True)
    ap.add_argument("--data", required=True, help="path to a clone of github.com/pmelchior/void-lensing")
    ap.add_argument("--out", default="void_lensing_compact_bound.png")
    args = ap.parse_args()
    main(args.results, args.data, args.out)
